"""
GPU Test Script for UAV Fault Detection Project
Author: Shivam
Institution: Cal Poly Pomona

This script verifies that PyTorch can access your NVIDIA GeForce MX130 GPU
and provides diagnostic information about your setup.

Run this FIRST before training any models!
"""

import torch
import sys
import platform

def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def test_gpu_setup():
    """Test GPU setup and provide diagnostic information."""
    
    print_section("SYSTEM INFORMATION")
    print(f"Python Version: {sys.version}")
    print(f"Platform: {platform.platform()}")
    print(f"Processor: {platform.processor()}")
    
    print_section("PYTORCH INFORMATION")
    print(f"PyTorch Version: {torch.__version__}")
    print(f"CUDA Available: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        print(f"CUDA Version: {torch.version.cuda}")
        print(f"cuDNN Version: {torch.backends.cudnn.version()}")
        print(f"Number of GPUs: {torch.cuda.device_count()}")
        
        print_section("GPU DETAILS")
        for i in range(torch.cuda.device_count()):
            print(f"\nGPU {i}: {torch.cuda.get_device_name(i)}")
            print(f"  Total Memory: {torch.cuda.get_device_properties(i).total_memory / 1024**3:.2f} GB")
            print(f"  CUDA Capability: {torch.cuda.get_device_properties(i).major}.{torch.cuda.get_device_properties(i).minor}")
            print(f"  Multi Processors: {torch.cuda.get_device_properties(i).multi_processor_count}")
        
        print_section("GPU MEMORY STATUS")
        for i in range(torch.cuda.device_count()):
            print(f"\nGPU {i}:")
            print(f"  Allocated: {torch.cuda.memory_allocated(i) / 1024**2:.2f} MB")
            print(f"  Cached: {torch.cuda.memory_reserved(i) / 1024**2:.2f} MB")
        
        print_section("SIMPLE GPU TEST")
        print("Creating tensors and performing operations on GPU...")
        
        try:
            # Create tensors on GPU
            device = torch.device('cuda:0')
            x = torch.randn(1000, 1000, device=device)
            y = torch.randn(1000, 1000, device=device)
            
            # Perform matrix multiplication
            import time
            start = time.time()
            z = torch.matmul(x, y)
            torch.cuda.synchronize()  # Wait for GPU to finish
            gpu_time = time.time() - start
            
            print(f"✓ GPU Test Successful!")
            print(f"  Matrix multiplication (1000x1000) took: {gpu_time*1000:.2f} ms")
            print(f"  Result shape: {z.shape}")
            print(f"  Result device: {z.device}")
            
            # Test on CPU for comparison
            print("\nComparing with CPU performance...")
            x_cpu = torch.randn(1000, 1000)
            y_cpu = torch.randn(1000, 1000)
            
            start = time.time()
            z_cpu = torch.matmul(x_cpu, y_cpu)
            cpu_time = time.time() - start
            
            print(f"  CPU time: {cpu_time*1000:.2f} ms")
            print(f"  Speedup: {cpu_time/gpu_time:.2f}x faster on GPU")
            
            print_section("NEURAL NETWORK TEST")
            print("Testing a simple neural network on GPU...")
            
            # Create a simple model
            model = torch.nn.Sequential(
                torch.nn.Linear(264, 128),  # DWT feature size
                torch.nn.ReLU(),
                torch.nn.Dropout(0.5),
                torch.nn.Linear(128, 20)  # Bebop classes
            ).to(device)
            
            # Test forward pass
            batch = torch.randn(512, 264, device=device)  # Batch size 512
            start = time.time()
            output = model(batch)
            torch.cuda.synchronize()
            forward_time = time.time() - start
            
            print(f"✓ Neural Network Test Successful!")
            print(f"  Input shape: {batch.shape}")
            print(f"  Output shape: {output.shape}")
            print(f"  Forward pass time: {forward_time*1000:.2f} ms")
            print(f"  Model parameters: {sum(p.numel() for p in model.parameters()):,}")
            
            print_section("CUDA STATUS: ✓ ALL TESTS PASSED")
            print("Your GPU is properly configured and ready for training!")
            print(f"Recommended device: cuda:0 (NVIDIA GeForce MX130)")
            
            return True
            
        except Exception as e:
            print(f"\n✗ GPU Test Failed!")
            print(f"Error: {str(e)}")
            print("\nTroubleshooting:")
            print("1. Make sure NVIDIA drivers are installed")
            print("2. Install CUDA toolkit compatible with PyTorch")
            print("3. Reinstall PyTorch with CUDA support:")
            print("   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")
            return False
    
    else:
        print_section("WARNING: CUDA NOT AVAILABLE")
        print("GPU acceleration is not available. Your models will train on CPU only.")
        print("\nThis could be because:")
        print("1. PyTorch was installed without CUDA support")
        print("2. NVIDIA drivers are not installed")
        print("3. CUDA toolkit is not installed")
        print("\nTo enable GPU:")
        print("1. Check GPU: Run 'nvidia-smi' in command prompt")
        print("2. Install CUDA toolkit from: https://developer.nvidia.com/cuda-downloads")
        print("3. Install PyTorch with CUDA:")
        print("   pip uninstall torch torchvision torchaudio")
        print("   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")
        
        print_section("CPU FALLBACK TEST")
        print("Testing on CPU (will be slower)...")
        
        try:
            x = torch.randn(1000, 1000)
            y = torch.randn(1000, 1000)
            z = torch.matmul(x, y)
            print("✓ CPU test successful - you can train on CPU (but it will be slower)")
            return False
        except Exception as e:
            print(f"✗ Even CPU test failed: {str(e)}")
            return False

def main():
    """Main function."""
    print("\n" + "=" * 70)
    print("  UAV FAULT DETECTION - GPU SETUP TEST")
    print("  Author: Shivam | Cal Poly Pomona")
    print("=" * 70)
    
    success = test_gpu_setup()
    
    print("\n" + "=" * 70)
    if success:
        print("  ✓ GPU SETUP: READY FOR TRAINING")
    else:
        print("  ⚠ GPU SETUP: ISSUES DETECTED (see above)")
    print("=" * 70 + "\n")
    
    return success

if __name__ == "__main__":
    main()
