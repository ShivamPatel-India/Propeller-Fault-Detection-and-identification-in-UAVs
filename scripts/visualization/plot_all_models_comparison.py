"""
All Models Accuracy Comparison Bar Chart
Compares all 13 UAV fault detection models
Color-coded by technique (DWT, FFT, EMD, Normalized)
"""

import json
import glob
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def load_all_results(results_dir='results/metrics'):
    """Load results from all model JSON files"""
    result_files = glob.glob(str(Path(results_dir) / "*_results.json"))
    
    models_data = []
    for file in sorted(result_files):
        with open(file, 'r') as f:
            results = json.load(f)
        
        models_data.append({
            'name': results['model_name'],
            'accuracy': results['test_results']['accuracy'] * 100,
            'qac': results['test_results']['qac'],
            'inference_ms': results['test_results']['avg_inference_time_ms']
        })
    
    return models_data

def get_technique_color(model_name):
    """Assign color based on technique"""
    if 'DWT' in model_name:
        return '#2E86AB', 'DWT'
    elif 'FFT' in model_name:
        return '#A23B72', 'FFT'
    elif 'EMD' in model_name:
        return '#F18F01', 'EMD'
    elif 'NORM' in model_name:
        return '#C73E1D', 'Normalized'
    else:
        return '#6A994E', 'Other'

def plot_all_models_comparison():
    """Create comprehensive bar chart of all models"""
    
    # Load data
    models_data = load_all_results()
    
    if not models_data:
        print("No model results found!")
        return
    
    # Sort by accuracy (descending)
    models_data.sort(key=lambda x: x['accuracy'], reverse=True)
    
    # Extract data
    model_names = [m['name'] for m in models_data]
    accuracies = [m['accuracy'] for m in models_data]
    colors = [get_technique_color(name)[0] for name in model_names]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(16, 10))
    
    # Create bar chart
    bars = ax.barh(model_names, accuracies, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add accuracy values on bars
    for i, (bar, acc) in enumerate(zip(bars, accuracies)):
        ax.text(acc - 1.5, bar.get_y() + bar.get_height()/2, 
               f'{acc:.2f}%', 
               ha='right', va='center', fontweight='bold', fontsize=10, color='white')
    
    # Add champion baseline line
    champion_acc = max(accuracies)
    ax.axvline(x=champion_acc, color='red', linestyle='--', linewidth=2, 
              label=f'Champion: {champion_acc:.2f}%', alpha=0.7)
    
    # Styling
    ax.set_xlabel('Accuracy (%)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Model', fontsize=14, fontweight='bold')
    ax.set_title('UAV Fault Detection - All 13 Models Performance Comparison', 
                fontsize=16, fontweight='bold', pad=20)
    
    # Set x-axis range
    ax.set_xlim(80, 100)
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    
    # Create custom legend for techniques
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#2E86AB', edgecolor='black', label='DWT'),
        Patch(facecolor='#A23B72', edgecolor='black', label='FFT'),
        Patch(facecolor='#F18F01', edgecolor='black', label='EMD'),
        Patch(facecolor='#C73E1D', edgecolor='black', label='Normalized'),
        plt.Line2D([0], [0], color='red', linewidth=2, linestyle='--', label=f'Champion ({champion_acc:.2f}%)')
    ]
    ax.legend(handles=legend_elements, loc='lower right', fontsize=11, framealpha=0.9)
    
    # Adjust layout
    plt.tight_layout()
    
    # Save
    output_dir = Path('results/plots/comparisons')
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / 'all_models_accuracy_comparison.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_file}")
    
    plt.close()

if __name__ == "__main__":
    print("Generating All Models Accuracy Comparison...")
    plot_all_models_comparison()
    print("✓ Complete!")
