"""
Training Pipeline for UAV Fault Detection Models
Includes PADRE-specific metrics: QAC and QACT
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
import numpy as np
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix
import time
from typing import Dict, Tuple, List
import logging
from pathlib import Path
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PADREMetrics:
    """
    PADRE-specific evaluation metrics
    
    QAC (Quality of Accurate Classification):
        QAC = A^3.0 * sqrt(ln(C))
        where A = accuracy, C = number of classes
    
    QACT (Quality of Accurate Classification considering Time):
        QACT = A^3.0 * sqrt(ln(C) / ln(1 + τ²))
        where τ = processing time in milliseconds
    """
    
    @staticmethod
    def calculate_qac(accuracy: float, num_classes: int) -> float:
        """
        Calculate QAC metric
        
        Args:
            accuracy: Classification accuracy (0-1)
            num_classes: Number of classes
        
        Returns:
            QAC score
        """
        if num_classes <= 1:
            return 0.0
        qac = (accuracy ** 3.0) * np.sqrt(np.log(num_classes))
        return qac
    
    @staticmethod
    def calculate_qact(accuracy: float, num_classes: int, processing_time_ms: float) -> float:
        """
        Calculate QACT metric considering processing time
        
        Args:
            accuracy: Classification accuracy (0-1)
            num_classes: Number of classes
            processing_time_ms: Processing time in milliseconds
        
        Returns:
            QACT score
        """
        if num_classes <= 1 or processing_time_ms <= 0:
            return 0.0
        
        numerator = np.log(num_classes)
        denominator = np.log(1 + processing_time_ms ** 2)
        
        qact = (accuracy ** 3.0) * np.sqrt(numerator / denominator)
        return qact
    
    @staticmethod
    def is_real_time_feasible(processing_time_ms: float, threshold_ms: float = 2.0) -> bool:
        """
        Check if processing time meets real-time requirements
        
        Args:
            processing_time_ms: Processing time in milliseconds
            threshold_ms: Real-time threshold (default: 2.0 ms)
        
        Returns:
            Boolean indicating if real-time feasible
        """
        return processing_time_ms < threshold_ms


class Trainer:
    """
    Trainer class for UAV fault detection models
    """
    
    def __init__(
        self,
        model: nn.Module,
        train_loader: DataLoader,
        val_loader: DataLoader,
        test_loader: DataLoader,
        metadata: Dict,
        config: Dict,
        device: str = 'cuda'
    ):
        self.model = model.to(device)
        self.train_loader = train_loader
        self.val_loader = val_loader
        self.test_loader = test_loader
        self.metadata = metadata
        self.config = config
        self.device = device
        
        # Loss and optimizer
        self.criterion = nn.CrossEntropyLoss()
        self.optimizer = optim.Adam(
            model.parameters(),
            lr=config.get('learning_rate', 0.001),
            weight_decay=config.get('weight_decay', 1e-5)
        )
        
        # Learning rate scheduler
        self.scheduler = optim.lr_scheduler.ReduceLROnPlateau(
            self.optimizer,
            mode='min',
            patience=config.get('scheduler_patience', 10),
            factor=config.get('scheduler_factor', 0.5)
        )
        
        # Training history
        self.history = {
            'train_loss': [],
            'train_acc': [],
            'val_loss': [],
            'val_acc': [],
            'learning_rates': []
        }
        
        # Best model tracking
        self.best_val_acc = 0.0
        self.best_model_state = None
        self.patience_counter = 0
        
        logger.info(f"Trainer initialized on device: {device}")
    
    def train_epoch(self) -> Tuple[float, float]:
        """Train for one epoch"""
        self.model.train()
        total_loss = 0.0
        correct = 0
        total = 0
        
        for batch_idx, (data, target) in enumerate(self.train_loader):
            data, target = data.to(self.device), target.to(self.device)
            
            # Zero gradients
            self.optimizer.zero_grad()
            
            # Forward pass
            output = self.model(data)
            loss = self.criterion(output, target)
            
            # Backward pass
            loss.backward()
            self.optimizer.step()
            
            # Statistics
            total_loss += loss.item()
            pred = output.argmax(dim=1)
            correct += pred.eq(target).sum().item()
            total += target.size(0)
        
        avg_loss = total_loss / len(self.train_loader)
        accuracy = correct / total
        
        return avg_loss, accuracy
    
    def validate(self, dataloader: DataLoader) -> Tuple[float, float]:
        """Validate model"""
        self.model.eval()
        total_loss = 0.0
        correct = 0
        total = 0
        
        with torch.no_grad():
            for data, target in dataloader:
                data, target = data.to(self.device), target.to(self.device)
                
                output = self.model(data)
                loss = self.criterion(output, target)
                
                total_loss += loss.item()
                pred = output.argmax(dim=1)
                correct += pred.eq(target).sum().item()
                total += target.size(0)
        
        avg_loss = total_loss / len(dataloader)
        accuracy = correct / total
        
        return avg_loss, accuracy
    
    def train(self, epochs: int, early_stopping_patience: int = 20) -> Dict:
        """
        Train the model for specified epochs
        
        Args:
            epochs: Number of training epochs
            early_stopping_patience: Patience for early stopping
        
        Returns:
            Training history dictionary
        """
        logger.info(f"Starting training for {epochs} epochs...")
        
        for epoch in range(epochs):
            epoch_start_time = time.time()
            
            # Train
            train_loss, train_acc = self.train_epoch()
            
            # Validate
            val_loss, val_acc = self.validate(self.val_loader)
            
            # Update scheduler
            self.scheduler.step(val_loss)
            
            # Save history
            self.history['train_loss'].append(train_loss)
            self.history['train_acc'].append(train_acc)
            self.history['val_loss'].append(val_loss)
            self.history['val_acc'].append(val_acc)
            self.history['learning_rates'].append(self.optimizer.param_groups[0]['lr'])
            
            epoch_time = time.time() - epoch_start_time
            
            # Print progress
            logger.info(f"Epoch {epoch+1}/{epochs} | "
                       f"Train Loss: {train_loss:.4f} | Train Acc: {train_acc:.4f} | "
                       f"Val Loss: {val_loss:.4f} | Val Acc: {val_acc:.4f} | "
                       f"Time: {epoch_time:.2f}s")
            
            # Save best model
            if val_acc > self.best_val_acc:
                self.best_val_acc = val_acc
                self.best_model_state = self.model.state_dict().copy()
                self.patience_counter = 0
                logger.info(f"✓ New best validation accuracy: {val_acc:.4f}")
            else:
                self.patience_counter += 1
            
            # Early stopping
            if self.patience_counter >= early_stopping_patience:
                logger.info(f"Early stopping triggered at epoch {epoch+1}")
                break
        
        # Load best model
        if self.best_model_state is not None:
            self.model.load_state_dict(self.best_model_state)
            logger.info(f"Loaded best model with validation accuracy: {self.best_val_acc:.4f}")
        
        return self.history
    
    def evaluate(self, dataloader: DataLoader) -> Dict:
        """
        Comprehensive evaluation with all metrics
        
        Returns:
            Dictionary with all evaluation metrics
        """
        self.model.eval()
        
        all_predictions = []
        all_targets = []
        all_probs = []
        inference_times = []
        
        with torch.no_grad():
            for data, target in dataloader:
                data, target = data.to(self.device), target.to(self.device)
                
                # Measure inference time
                start_time = time.time()
                output = self.model(data)
                end_time = time.time()
                
                # Time per sample in milliseconds
                batch_time_ms = (end_time - start_time) * 1000
                per_sample_time_ms = batch_time_ms / data.size(0)
                inference_times.append(per_sample_time_ms)
                
                # Get predictions and probabilities
                probs = torch.softmax(output, dim=1)
                pred = output.argmax(dim=1)
                
                all_predictions.extend(pred.cpu().numpy())
                all_targets.extend(target.cpu().numpy())
                all_probs.extend(probs.cpu().numpy())
        
        # Convert to numpy
        y_true = np.array(all_targets)
        y_pred = np.array(all_predictions)
        y_probs = np.array(all_probs)
        
        # Standard metrics
        accuracy = accuracy_score(y_true, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(
            y_true, y_pred, average='weighted', zero_division=0
        )
        conf_matrix = confusion_matrix(y_true, y_pred)
        
        # Processing time statistics
        avg_inference_time_ms = np.mean(inference_times)
        
        # PADRE metrics
        num_classes = self.metadata['num_classes']
        qac = PADREMetrics.calculate_qac(accuracy, num_classes)
        qact = PADREMetrics.calculate_qact(accuracy, num_classes, avg_inference_time_ms)
        real_time_feasible = PADREMetrics.is_real_time_feasible(avg_inference_time_ms, 2.0)
        
        results = {
            'accuracy': float(accuracy),
            'precision': float(precision),
            'recall': float(recall),
            'f1_score': float(f1),
            'confusion_matrix': conf_matrix.tolist(),
            'num_classes': num_classes,
            'qac': float(qac),
            'qact': float(qact),
            'avg_inference_time_ms': float(avg_inference_time_ms),
            'real_time_feasible': bool(real_time_feasible),
            'predictions': y_pred.tolist(),
            'targets': y_true.tolist()
        }
        
        return results
    
    def save_model(self, save_path: Path, metadata: Dict = None):
        """Save model and training information"""
        save_dict = {
            'model_state_dict': self.model.state_dict(),
            'optimizer_state_dict': self.optimizer.state_dict(),
            'history': self.history,
            'best_val_acc': self.best_val_acc,
            'metadata': metadata
        }
        torch.save(save_dict, save_path)
        logger.info(f"Model saved to {save_path}")
    
    def load_model(self, load_path: Path):
        """Load model from checkpoint"""
        checkpoint = torch.load(load_path, map_location=self.device, weights_only=False)
        self.model.load_state_dict(checkpoint['model_state_dict'])
        self.optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
        self.history = checkpoint.get('history', {})
        self.best_val_acc = checkpoint.get('best_val_acc', 0.0)
        logger.info(f"Model loaded from {load_path}")
        return checkpoint.get('metadata', {})


def print_evaluation_results(results: Dict, model_name: str):
    """Pretty print evaluation results"""
    print("\n" + "=" * 80)
    print(f"EVALUATION RESULTS: {model_name}")
    print("=" * 80)
    
    print(f"\n📊 Standard Metrics:")
    print(f"  Accuracy:  {results['accuracy']:.4f} ({results['accuracy']*100:.2f}%)")
    print(f"  Precision: {results['precision']:.4f}")
    print(f"  Recall:    {results['recall']:.4f}")
    print(f"  F1-Score:  {results['f1_score']:.4f}")
    
    print(f"\n⚡ PADRE Metrics:")
    print(f"  QAC (Quality of Accurate Classification): {results['qac']:.4f}")
    print(f"  QACT (considering Time): {results['qact']:.4f}")
    
    print(f"\n⏱️  Performance:")
    print(f"  Average Inference Time: {results['avg_inference_time_ms']:.3f} ms")
    print(f"  Real-time Feasible (< 2ms): {'✓ YES' if results['real_time_feasible'] else '✗ NO'}")
    
    print(f"\n🎯 Model Info:")
    print(f"  Number of Classes: {results['num_classes']}")
    
    print("=" * 80 + "\n")


if __name__ == "__main__":
    # Test the training pipeline
    print("Training Pipeline Test")
    print("This module should be imported and used with actual data and models")
