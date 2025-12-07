"""
Main Training Script for UAV Fault Detection
Orchestrates training of all models defined in config.py
"""

import torch
import argparse
from pathlib import Path
import json
import logging
from datetime import datetime
import sys

# Import our modules
import config
from src.data_loaders.dwt_dataset import create_dataloaders
from src.models.neural_networks import create_model
from src.training.trainer import Trainer, print_evaluation_results

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def train_single_model(
    model_name: str,
    model_config: dict,
    device: str = 'cuda'
) -> dict:
    """
    Train a single model
    
    Args:
        model_name: Name of the model (e.g., 'B-DWT-AG-16-20')
        model_config: Configuration dictionary for the model
        device: Device to train on ('cuda' or 'cpu')
    
    Returns:
        Dictionary with training results and metrics
    """
    logger.info(f"\n{'='*80}")
    logger.info(f"Training Model: {model_name}")
    logger.info(f"{'='*80}")
    
    # Get drone configuration
    drone_type = model_config['drone']
    drone_config = config.DRONE_CONFIG[drone_type]
    
    logger.info(f"Drone: {drone_config['name']}")
    logger.info(f"Data type: {model_config['data_type']}")
    logger.info(f"Sensors: {model_config['sensors']}")
    logger.info(f"Window size: {model_config['window_size']}")
    logger.info(f"Number of classes: {model_config['num_classes']}")
    
    try:
        # Create dataloaders based on data type
        logger.info("\n📦 Loading data...")
        data_type = model_config['data_type']

        if data_type == 'fft':
            # Use FFT loader
            from src.data_loaders.fft_dataset import create_dataloaders as create_fft_loaders
            train_loader, val_loader, test_loader, input_dim = create_fft_loaders(
                model_name=model_name,
                batch_size=config.TRAINING_CONFIG['batch_size']
            )
            # Create metadata dict to match expected format
            metadata = {
                'input_dim': input_dim,
                'num_classes': model_config['num_classes'],
                'train_samples': len(train_loader.dataset),
                'val_samples': len(val_loader.dataset),
                'test_samples': len(test_loader.dataset)
            }
        elif data_type == 'normalized':
            # Use Normalized loader
            from src.data_loaders.normalized_dataset import create_dataloaders as create_norm_loaders
            train_loader, val_loader, test_loader, input_dim = create_norm_loaders(
                model_name=model_name,
                batch_size=config.TRAINING_CONFIG['batch_size']
            )
            # Create metadata dict to match expected format
            metadata = {
                'input_dim': input_dim,
                'num_classes': model_config['num_classes'],
                'train_samples': len(train_loader.dataset),
                'val_samples': len(val_loader.dataset),
                'test_samples': len(test_loader.dataset)
            }
        elif data_type == 'emd':
            # Use EMD loader
            from src.data_loaders.emd_dataset import create_dataloaders as create_emd_loaders
            train_loader, val_loader, test_loader, input_dim = create_emd_loaders(
                model_name=model_name,
                batch_size=config.TRAINING_CONFIG['batch_size']
            )
            # Create metadata dict to match expected format
            metadata = {
                'input_dim': input_dim,
                'num_classes': model_config['num_classes'],
                'train_samples': len(train_loader.dataset),
                'val_samples': len(val_loader.dataset),
                'test_samples': len(test_loader.dataset)
            }
        elif data_type == 'dwt':
            # Use existing DWT loader
            train_loader, val_loader, test_loader, metadata = create_dataloaders(
                data_path=drone_config['data_path'],
                drone_type=drone_type,
                sensors=model_config['sensors'],
                window_size=model_config['window_size'],
                fault_codes=drone_config['fault_codes'],
                batch_size=config.TRAINING_CONFIG['batch_size'],
                train_split=config.TRAINING_CONFIG['train_split'],
                val_split=config.TRAINING_CONFIG['val_split'],
                test_split=config.TRAINING_CONFIG['test_split'],
                random_seed=config.TRAINING_CONFIG['random_seed'],
                num_workers=config.TRAINING_CONFIG['num_workers'],
                normalize=True
            )
        else:
            raise ValueError(f"Data type '{data_type}' not supported yet. Only 'dwt', 'fft', 'normalized', and 'emd' are supported.")
        
        logger.info(f"✓ Data loaded successfully")
        logger.info(f"  Input dimension: {metadata['input_dim']}")
        logger.info(f"  Train samples: {metadata['train_samples']}")
        logger.info(f"  Val samples: {metadata['val_samples']}")
        logger.info(f"  Test samples: {metadata['test_samples']}")
        
        # Create model
        logger.info("\n🏗️  Creating model...")
        model = create_model(model_config, metadata)
        logger.info(f"✓ Model created successfully")
        
        # Create trainer
        trainer = Trainer(
            model=model,
            train_loader=train_loader,
            val_loader=val_loader,
            test_loader=test_loader,
            metadata=metadata,
            config=config.TRAINING_CONFIG,
            device=device
        )
        
        # Train
        logger.info(f"\n🚀 Starting training...")
        history = trainer.train(
            epochs=config.TRAINING_CONFIG['epochs'],
            early_stopping_patience=config.TRAINING_CONFIG['early_stopping_patience']
        )
        
        # Evaluate on test set
        logger.info(f"\n📊 Evaluating on test set...")
        test_results = trainer.evaluate(test_loader)
        
        # Print results
        print_evaluation_results(test_results, model_name)
        
        # Save model
        model_save_path = config.get_model_save_path(model_name)
        trainer.save_model(model_save_path, {
            'model_name': model_name,
            'model_config': model_config,
            'metadata': metadata,
            'test_results': test_results
        })
        
        # Save results to JSON
        results_path = Path(config.METRICS_DIR) / f"{model_name}_results.json"
        with open(results_path, 'w') as f:
            json.dump({
                'model_name': model_name,
                'model_config': model_config,
                'metadata': metadata,
                'history': history,
                'test_results': test_results,
                'training_time': datetime.now().isoformat()
            }, f, indent=2)
        
        logger.info(f"✓ Results saved to {results_path}")
        
        return {
            'success': True,
            'model_name': model_name,
            'test_accuracy': test_results['accuracy'],
            'qac': test_results['qac'],
            'qact': test_results['qact'],
            'real_time_feasible': test_results['real_time_feasible']
        }
    
    except Exception as e:
        logger.error(f"❌ Error training {model_name}: {e}")
        import traceback
        traceback.print_exc()
        return {
            'success': False,
            'model_name': model_name,
            'error': str(e)
        }


def train_all_models(priority_filter: str = None, device: str = 'cuda'):
    """
    Train all models or filtered by priority
    
    Args:
        priority_filter: 'critical', 'medium', or None for all
        device: Device to train on
    """
    models_to_train = config.MODELS_TO_BUILD
    
    if priority_filter:
        models_to_train = {
            name: cfg for name, cfg in models_to_train.items()
            if cfg.get('priority') == priority_filter
        }
    
    logger.info(f"\n{'='*80}")
    logger.info(f"TRAINING {len(models_to_train)} MODELS")
    if priority_filter:
        logger.info(f"Priority filter: {priority_filter.upper()}")
    logger.info(f"Device: {device}")
    logger.info(f"{'='*80}\n")
    
    results_summary = []
    
    for idx, (model_name, model_config) in enumerate(models_to_train.items(), 1):
        logger.info(f"\n[{idx}/{len(models_to_train)}] Processing: {model_name}")
        result = train_single_model(model_name, model_config, device)
        results_summary.append(result)
    
    # Print summary
    print("\n" + "=" * 80)
    print("TRAINING SUMMARY")
    print("=" * 80)
    
    successful = [r for r in results_summary if r['success']]
    failed = [r for r in results_summary if not r['success']]
    
    print(f"\n✓ Successful: {len(successful)}/{len(results_summary)}")
    print(f"✗ Failed: {len(failed)}/{len(results_summary)}")
    
    if successful:
        print("\n📊 Model Performance:")
        print(f"{'Model':<20} {'Accuracy':<12} {'QAC':<10} {'QACT':<10} {'Real-time':<12}")
        print("-" * 80)
        for result in successful:
            rt = "✓ YES" if result['real_time_feasible'] else "✗ NO"
            print(f"{result['model_name']:<20} "
                  f"{result['test_accuracy']:.4f} ({result['test_accuracy']*100:>5.2f}%)  "
                  f"{result['qac']:<10.4f} "
                  f"{result['qact']:<10.4f} "
                  f"{rt:<12}")
    
    if failed:
        print("\n❌ Failed Models:")
        for result in failed:
            print(f"  - {result['model_name']}: {result['error']}")
    
    print("=" * 80)
    
    # Save summary
    summary_path = config.METRICS_DIR / "training_summary.json"
    with open(summary_path, 'w') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'total_models': len(results_summary),
            'successful': len(successful),
            'failed': len(failed),
            'results': results_summary
        }, f, indent=2)
    
    logger.info(f"\n✓ Training summary saved to {summary_path}")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Train UAV Fault Detection Models')
    parser.add_argument('--model', type=str, help='Specific model to train (e.g., B-DWT-AG-16-20)')
    parser.add_argument('--priority', type=str, choices=['critical', 'medium'], 
                       help='Train models by priority')
    parser.add_argument('--all', action='store_true', help='Train all models')
    parser.add_argument('--device', type=str, default='cuda', choices=['cuda', 'cpu'],
                       help='Device to train on')
    parser.add_argument('--test', action='store_true', help='Run quick test')
    
    args = parser.parse_args()
    
    # Check CUDA availability
    if args.device == 'cuda' and not torch.cuda.is_available():
        logger.warning("CUDA not available, falling back to CPU")
        args.device = 'cpu'
    
    # Print configuration
    config.print_config()
    
    if args.test:
        logger.info("\n🧪 Running test mode...")
        # Test with first critical model
        critical_models = config.get_critical_models()
        if critical_models:
            test_model = critical_models[0]
            logger.info(f"Testing with model: {test_model}")
            result = train_single_model(
                test_model,
                config.MODELS_TO_BUILD[test_model],
                args.device
            )
            print(f"\nTest result: {result}")
        else:
            logger.error("No critical models found for testing")
    
    elif args.model:
        # Train specific model
        if args.model not in config.MODELS_TO_BUILD:
            logger.error(f"Model '{args.model}' not found in configuration")
            logger.info(f"Available models: {list(config.MODELS_TO_BUILD.keys())}")
            sys.exit(1)
        
        result = train_single_model(
            args.model,
            config.MODELS_TO_BUILD[args.model],
            args.device
        )
    
    elif args.all or args.priority:
        # Train multiple models
        train_all_models(args.priority, args.device)
    
    else:
        parser.print_help()
        print("\nExamples:")
        print("  python main_train.py --model B-DWT-AG-16-20")
        print("  python main_train.py --priority critical")
        print("  python main_train.py --all")
        print("  python main_train.py --test")


if __name__ == "__main__":
    main()