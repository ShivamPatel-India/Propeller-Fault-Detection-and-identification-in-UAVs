"""
Project Structure Setup Script
Author: Shivam
Institution: Cal Poly Pomona

This script creates the complete directory structure for the UAV Fault Detection project.
Run this after installing dependencies.
"""

import os

def create_directory_structure(base_path="C:/CS-6950/UAV_Fault_Detection"):
    """
    Create the complete directory structure for the project.
    
    Args:
        base_path: Root directory for the project (default: C:/CS-6950/UAV_Fault_Detection)
    """
    
    # Define directory structure
    directories = [
        # Source code directories
        "src",
        "src/data_loaders",
        "src/models",
        "src/training",
        "src/evaluation",
        "src/utils",
        
        # Experiment directories
        "experiments",
        "experiments/Bebop_DWT",
        "experiments/Bebop_DWT/trained_models",
        "experiments/Bebop_DWT/results",
        "experiments/Bebop_FFT",
        "experiments/Bebop_FFT/trained_models",
        "experiments/Bebop_FFT/results",
        "experiments/Bebop_Raw",
        "experiments/Bebop_Raw/trained_models",
        "experiments/Bebop_Raw/results",
        "experiments/Bebop_Normalized",
        "experiments/Bebop_Normalized/trained_models",
        "experiments/Bebop_Normalized/results",
        "experiments/Solo_DWT",
        "experiments/Solo_DWT/trained_models",
        "experiments/Solo_DWT/results",
        "experiments/Solo_FFT",
        "experiments/Solo_FFT/trained_models",
        "experiments/Solo_FFT/results",
        "experiments/Solo_Raw",
        "experiments/Solo_Raw/trained_models",
        "experiments/Solo_Raw/results",
        "experiments/Solo_Normalized",
        "experiments/Solo_Normalized/trained_models",
        "experiments/Solo_Normalized/results",
        
        # Results directories
        "results",
        "results/models",
        "results/plots",
        "results/plots/confusion_matrices",
        "results/plots/training_curves",
        "results/plots/comparisons",
        "results/metrics",
        
        # Documentation
        "docs",
        
        # Logs
        "logs",
    ]
    
    print("=" * 70)
    print("  CREATING PROJECT DIRECTORY STRUCTURE")
    print("=" * 70)
    print(f"\nBase Path: {base_path}\n")
    
    created_count = 0
    existing_count = 0
    
    for directory in directories:
        full_path = os.path.join(base_path, directory)
        if not os.path.exists(full_path):
            os.makedirs(full_path, exist_ok=True)
            print(f"✓ Created: {directory}")
            created_count += 1
        else:
            print(f"  Exists: {directory}")
            existing_count += 1
    
    print("\n" + "=" * 70)
    print(f"  Summary:")
    print(f"  - Directories created: {created_count}")
    print(f"  - Directories already existing: {existing_count}")
    print(f"  - Total: {len(directories)}")
    print("=" * 70)
    
    # Create placeholder __init__.py files in source directories
    print("\nCreating __init__.py files...")
    init_files = [
        "src/__init__.py",
        "src/data_loaders/__init__.py",
        "src/models/__init__.py",
        "src/training/__init__.py",
        "src/evaluation/__init__.py",
        "src/utils/__init__.py",
    ]
    
    for init_file in init_files:
        full_path = os.path.join(base_path, init_file)
        if not os.path.exists(full_path):
            with open(full_path, 'w') as f:
                f.write('"""Package initialization."""\n')
            print(f"✓ Created: {init_file}")
    
    print("\n✓ Project structure created successfully!")
    print(f"\nNext steps:")
    print(f"1. Run: python test_gpu.py")
    print(f"2. Verify config.py has correct data paths")
    print(f"3. Install requirements: pip install -r requirements.txt")
    print(f"4. Start building data loaders\n")

def main():
    """Main function."""
    # You can change this to your desired base path
    base_path = input("Enter base path for project (default: C:/CS-6950/UAV_Fault_Detection): ").strip()
    
    if not base_path:
        base_path = "C:/CS-6950/UAV_Fault_Detection"
    
    # Create the base directory if it doesn't exist
    if not os.path.exists(base_path):
        os.makedirs(base_path, exist_ok=True)
        print(f"\n✓ Created base directory: {base_path}\n")
    
    create_directory_structure(base_path)

if __name__ == "__main__":
    main()
