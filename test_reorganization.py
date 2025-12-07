"""
Complete reorganization test script
"""
import sys
from pathlib import Path

def test_imports():
    """Test all imports work"""
    print("Testing imports...")
    try:
        from src.data_loaders.dwt_dataset import create_dataloaders
        print("  ✓ Data loader")
        
        from src.models.neural_networks import create_model
        print("  ✓ Models")
        
        from src.training.trainer import Trainer
        print("  ✓ Trainer")
        
        import config
        print("  ✓ Config")
        
        return True
    except Exception as e:
        print(f"  ✗ Import failed: {e}")
        return False

def test_structure():
    """Test folder structure"""
    print("\nTesting folder structure...")
    required = [
        "src/data_loaders/dwt_dataset.py",
        "src/models/neural_networks.py",
        "src/training/trainer.py",
        "scripts/analysis/compare_models.py",
        "scripts/visualization/plot_confusion_matrix.py",
        "results/models",
        "results/metrics",
        "config.py",
        "main_train.py"
    ]
    
    all_exist = True
    for path in required:
        p = Path(path)
        if p.exists():
            print(f"  ✓ {path}")
        else:
            print(f"  ✗ {path} (missing)")
            all_exist = False
    
    return all_exist

def test_saved_models():
    """Test if models can be loaded"""
    print("\nTesting saved models...")
    try:
        import torch
        model_path = Path("results/models/B-DWT-AG-16-20_best.pth")
        
        if model_path.exists():
            # Fix: Add weights_only=False for PyTorch 2.6+
            checkpoint = torch.load(model_path, map_location='cpu', weights_only=False)
            print(f"  ✓ Model loaded: {model_path.name}")
            print(f"    Keys: {list(checkpoint.keys())}")
            return True
        else:
            print(f"  ⚠ No saved models found (train one first)")
            return True  # Not a failure
    except Exception as e:
        print(f"  ✗ Model loading failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 80)
    print("REORGANIZATION TEST SUITE")
    print("=" * 80)
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Structure", test_structure()))
    results.append(("Models", test_saved_models()))
    
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{name:<20} {status}")
    
    print("=" * 80)
    
    if all(r[1] for r in results):
        print("\n🎉 ALL TESTS PASSED! Reorganization successful!")
        print("\nNext steps:")
        print("  1. Run: python main_train.py --test")
        print("  2. Test visualization scripts")
        print("  3. Train remaining models")
    else:
        print("\n⚠️  Some tests failed. Check errors above.")
    
    sys.exit(0 if all(r[1] for r in results) else 1)