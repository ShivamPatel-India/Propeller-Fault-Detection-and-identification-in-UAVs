"""
Neural Network Models for UAV Fault Detection
Implements Feedforward ANN and Conv1D architectures based on PADRE papers
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from typing import List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FeedforwardClassifier(nn.Module):
    """
    Feedforward Neural Network for fault classification
    
    Based on PADRE paper findings:
    - Single hidden layer with 50-196 neurons performs best
    - Dropout for regularization
    - ReLU activation
    
    Args:
        input_dim: Number of input features
        hidden_layers: List of hidden layer sizes [128, 64]
        num_classes: Number of output classes
        dropout: Dropout probability (default: 0.3)
    """
    
    def __init__(
        self,
        input_dim: int,
        hidden_layers: List[int],
        num_classes: int,
        dropout: float = 0.3
    ):
        super(FeedforwardClassifier, self).__init__()
        
        self.input_dim = input_dim
        self.hidden_layers = hidden_layers
        self.num_classes = num_classes
        self.dropout_prob = dropout
        
        # Build layers
        layers = []
        prev_dim = input_dim
        
        for i, hidden_dim in enumerate(hidden_layers):
            # Linear layer
            layers.append(nn.Linear(prev_dim, hidden_dim))
            # Batch normalization
            layers.append(nn.BatchNorm1d(hidden_dim))
            # ReLU activation
            layers.append(nn.ReLU())
            # Dropout
            layers.append(nn.Dropout(dropout))
            
            prev_dim = hidden_dim
        
        # Output layer
        layers.append(nn.Linear(prev_dim, num_classes))
        
        self.network = nn.Sequential(*layers)
        
        # Initialize weights
        self._initialize_weights()
        
        logger.info(f"Created Feedforward model: {input_dim} -> {hidden_layers} -> {num_classes}")
    
    def _initialize_weights(self):
        """Initialize network weights using He initialization"""
        for m in self.modules():
            if isinstance(m, nn.Linear):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
                if m.bias is not None:
                    nn.init.constant_(m.bias, 0)
            elif isinstance(m, nn.BatchNorm1d):
                nn.init.constant_(m.weight, 1)
                nn.init.constant_(m.bias, 0)
    
    def forward(self, x):
        """Forward pass"""
        return self.network(x)
    
    def get_num_parameters(self):
        """Get total number of parameters"""
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


class Conv1DClassifier(nn.Module):
    """
    1D Convolutional Neural Network for time-series fault classification
    
    Based on PADRE paper findings:
    - 2-10 convolutional filters
    - Kernel sizes 4-360
    - Max pooling for downsampling
    - Fully connected layers for classification
    
    Args:
        input_dim: Number of input features (sequence length)
        num_filters: List of filter counts for each conv layer [32, 64, 128]
        kernel_sizes: List of kernel sizes for each conv layer [5, 5, 5]
        num_classes: Number of output classes
        dropout: Dropout probability (default: 0.3)
    """
    
    def __init__(
        self,
        input_dim: int,
        num_filters: List[int] = [32, 64, 128],
        kernel_sizes: List[int] = [5, 5, 5],
        num_classes: int = 20,
        dropout: float = 0.3
    ):
        super(Conv1DClassifier, self).__init__()
        
        self.input_dim = input_dim
        self.num_filters = num_filters
        self.kernel_sizes = kernel_sizes
        self.num_classes = num_classes
        self.dropout_prob = dropout
        
        # Input is (batch, features) -> reshape to (batch, 1, features) for Conv1D
        # Conv1D expects (batch, channels, sequence_length)
        
        conv_layers = []
        in_channels = 1
        
        for filters, kernel_size in zip(num_filters, kernel_sizes):
            conv_layers.append(nn.Conv1d(in_channels, filters, kernel_size, padding=kernel_size//2))
            conv_layers.append(nn.BatchNorm1d(filters))
            conv_layers.append(nn.ReLU())
            conv_layers.append(nn.MaxPool1d(2))
            conv_layers.append(nn.Dropout(dropout))
            in_channels = filters
        
        self.conv_layers = nn.Sequential(*conv_layers)
        
        # Calculate size after convolutions
        # Each maxpool reduces by factor of 2
        conv_output_size = input_dim // (2 ** len(num_filters))
        fc_input_size = conv_output_size * num_filters[-1]
        
        # Fully connected layers
        self.fc_layers = nn.Sequential(
            nn.Linear(fc_input_size, 256),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(256, 128),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(128, num_classes)
        )
        
        self._initialize_weights()
        
        logger.info(f"Created Conv1D model: {input_dim} -> Conv({num_filters}) -> FC(256,128) -> {num_classes}")
    
    def _initialize_weights(self):
        """Initialize network weights"""
        for m in self.modules():
            if isinstance(m, nn.Conv1d):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
                if m.bias is not None:
                    nn.init.constant_(m.bias, 0)
            elif isinstance(m, nn.Linear):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
                if m.bias is not None:
                    nn.init.constant_(m.bias, 0)
            elif isinstance(m, (nn.BatchNorm1d, nn.BatchNorm2d)):
                nn.init.constant_(m.weight, 1)
                nn.init.constant_(m.bias, 0)
    
    def forward(self, x):
        """Forward pass"""
        # Reshape: (batch, features) -> (batch, 1, features)
        x = x.unsqueeze(1)
        
        # Convolutional layers
        x = self.conv_layers(x)
        
        # Flatten
        x = x.view(x.size(0), -1)
        
        # Fully connected layers
        x = self.fc_layers(x)
        
        return x
    
    def get_num_parameters(self):
        """Get total number of parameters"""
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


class SimpleFeedforward(nn.Module):
    """
    Simple feedforward network with single hidden layer
    Used for baseline comparisons
    
    Args:
        input_dim: Number of input features
        hidden_dim: Hidden layer size (default: 128)
        num_classes: Number of output classes
        dropout: Dropout probability (default: 0.3)
    """
    
    def __init__(
        self,
        input_dim: int,
        hidden_dim: int = 128,
        num_classes: int = 20,
        dropout: float = 0.3
    ):
        super(SimpleFeedforward, self).__init__()
        
        self.network = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.BatchNorm1d(hidden_dim),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim, num_classes)
        )
        
        self._initialize_weights()
        
        logger.info(f"Created Simple Feedforward: {input_dim} -> {hidden_dim} -> {num_classes}")
    
    def _initialize_weights(self):
        """Initialize weights"""
        for m in self.modules():
            if isinstance(m, nn.Linear):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
                if m.bias is not None:
                    nn.init.constant_(m.bias, 0)
            elif isinstance(m, nn.BatchNorm1d):
                nn.init.constant_(m.weight, 1)
                nn.init.constant_(m.bias, 0)
    
    def forward(self, x):
        return self.network(x)
    
    def get_num_parameters(self):
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


def create_model(model_config: dict, metadata: dict):
    """
    Factory function to create appropriate model based on configuration
    
    Args:
        model_config: Model configuration dictionary from config.py
        metadata: Dataset metadata with input_dim and num_classes
    
    Returns:
        PyTorch model
    """
    input_dim = metadata['input_dim']
    num_classes = metadata['num_classes']
    architecture = model_config.get('architecture', 'feedforward')
    
    if architecture == 'feedforward':
        model = FeedforwardClassifier(
            input_dim=input_dim,
            hidden_layers=model_config['hidden_layers'],
            num_classes=num_classes,
            dropout=model_config.get('dropout', 0.3)
        )
    elif architecture == 'conv1d':
        model = Conv1DClassifier(
            input_dim=input_dim,
            num_filters=model_config.get('conv_filters', [32, 64, 128]),
            kernel_sizes=model_config.get('kernel_sizes', [5, 5, 5]),
            num_classes=num_classes,
            dropout=model_config.get('dropout', 0.3)
        )
    elif architecture == 'simple':
        model = SimpleFeedforward(
            input_dim=input_dim,
            hidden_dim=model_config.get('hidden_dim', 128),
            num_classes=num_classes,
            dropout=model_config.get('dropout', 0.3)
        )
    else:
        raise ValueError(f"Unknown architecture: {architecture}")
    
    logger.info(f"Model has {model.get_num_parameters():,} trainable parameters")
    
    return model


def model_summary(model, input_size):
    """Print model summary"""
    print("=" * 80)
    print("MODEL ARCHITECTURE")
    print("=" * 80)
    print(model)
    print("=" * 80)
    print(f"Total parameters: {model.get_num_parameters():,}")
    print("=" * 80)
    
    # Test forward pass
    dummy_input = torch.randn(1, input_size)
    try:
        with torch.no_grad():
            output = model(dummy_input)
        print(f"Input shape: {dummy_input.shape}")
        print(f"Output shape: {output.shape}")
        print("=" * 80)
    except Exception as e:
        print(f"Error in forward pass: {e}")
        print("=" * 80)


if __name__ == "__main__":
    print("Testing Neural Network Models...\n")
    
    # Test Feedforward model
    print("1. Feedforward Classifier")
    model1 = FeedforwardClassifier(
        input_dim=528,  # 264 accel + 264 gyro
        hidden_layers=[256, 128, 64],
        num_classes=20,
        dropout=0.3
    )
    model_summary(model1, 528)
    
    # Test Conv1D model
    print("\n2. Conv1D Classifier")
    model2 = Conv1DClassifier(
        input_dim=528,
        num_filters=[32, 64, 128],
        kernel_sizes=[5, 5, 5],
        num_classes=20,
        dropout=0.3
    )
    model_summary(model2, 528)
    
    # Test Simple model
    print("\n3. Simple Feedforward")
    model3 = SimpleFeedforward(
        input_dim=528,
        hidden_dim=128,
        num_classes=20,
        dropout=0.3
    )
    model_summary(model3, 528)
