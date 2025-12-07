"""
Technique Performance Comparison
Box/Violin plot comparing DWT, FFT, EMD, and Normalized techniques
"""

import json
import glob
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import seaborn as sns

def load_results_by_technique(results_dir='results/metrics'):
    """Load and organize results by technique"""
    result_files = glob.glob(str(Path(results_dir) / "*_results.json"))
    
    technique_data = {
        'DWT': [],
        'FFT': [],
        'EMD': [],
        'Normalized': []
    }
    
    for file in result_files:
        with open(file, 'r') as f:
            results = json.load(f)
        
        model_name = results['model_name']
        accuracy = results['test_results']['accuracy'] * 100
        
        # Categorize by technique
        if 'DWT' in model_name:
            technique_data['DWT'].append(accuracy)
        elif 'FFT' in model_name:
            technique_data['FFT'].append(accuracy)
        elif 'EMD' in model_name:
            technique_data['EMD'].append(accuracy)
        elif 'NORM' in model_name:
            technique_data['Normalized'].append(accuracy)
    
    return technique_data

def plot_technique_comparison():
    """Create box plot comparing techniques"""
    
    # Load data
    technique_data = load_results_by_technique()
    
    # Prepare data for plotting
    data_to_plot = []
    labels = []
    colors = []
    
    technique_colors = {
        'DWT': '#2E86AB',
        'FFT': '#A23B72',
        'EMD': '#F18F01',
        'Normalized': '#C73E1D'
    }
    
    for technique, accuracies in technique_data.items():
        if accuracies:  # Only include if we have data
            data_to_plot.append(accuracies)
            labels.append(f'{technique}\n(n={len(accuracies)})')
            colors.append(technique_colors[technique])
    
    # Create figure with two subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Subplot 1: Box plot
    bp = ax1.boxplot(data_to_plot, labels=labels, patch_artist=True,
                     showmeans=True, meanline=True,
                     boxprops=dict(linewidth=2),
                     whiskerprops=dict(linewidth=2),
                     capprops=dict(linewidth=2),
                     medianprops=dict(linewidth=2.5, color='red'),
                     meanprops=dict(linewidth=2, linestyle='--', color='blue'))
    
    # Color the boxes
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    
    ax1.set_ylabel('Accuracy (%)', fontsize=13, fontweight='bold')
    ax1.set_title('Technique Performance Distribution (Box Plot)', fontsize=14, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3, linestyle='--')
    ax1.set_ylim(80, 100)
    
    # Add legend for box plot
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='red', linewidth=2.5, label='Median'),
        Line2D([0], [0], color='blue', linewidth=2, linestyle='--', label='Mean')
    ]
    ax1.legend(handles=legend_elements, loc='lower right', fontsize=10)
    
    # Subplot 2: Violin plot
    parts = ax2.violinplot(data_to_plot, positions=range(1, len(data_to_plot)+1),
                           showmeans=True, showmedians=True)
    
    # Color the violins
    for i, (pc, color) in enumerate(zip(parts['bodies'], colors)):
        pc.set_facecolor(color)
        pc.set_alpha(0.7)
        pc.set_edgecolor('black')
        pc.set_linewidth(1.5)
    
    # Style violin plot elements
    for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians', 'cmeans'):
        if partname in parts:
            vp = parts[partname]
            vp.set_edgecolor('black')
            vp.set_linewidth(2)
    
    ax2.set_xticks(range(1, len(labels)+1))
    ax2.set_xticklabels(labels)
    ax2.set_ylabel('Accuracy (%)', fontsize=13, fontweight='bold')
    ax2.set_title('Technique Performance Distribution (Violin Plot)', fontsize=14, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3, linestyle='--')
    ax2.set_ylim(80, 100)
    
    # Add statistics text
    stats_text = "Summary Statistics:\n"
    for technique, accuracies in technique_data.items():
        if accuracies:
            stats_text += f"\n{technique}:"
            stats_text += f"\n  Mean: {np.mean(accuracies):.2f}%"
            stats_text += f"\n  Std: {np.std(accuracies):.2f}%"
            stats_text += f"\n  Range: {np.min(accuracies):.2f}% - {np.max(accuracies):.2f}%"
    
    # Add text box
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
    ax2.text(0.02, 0.98, stats_text, transform=ax2.transAxes, fontsize=9,
            verticalalignment='top', bbox=props, family='monospace')
    
    # Overall title
    fig.suptitle('Signal Processing Technique Performance Comparison', 
                fontsize=16, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    
    # Save
    output_dir = Path('results/plots/comparisons')
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / 'technique_performance_comparison.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_file}")
    
    plt.close()

if __name__ == "__main__":
    print("Generating Technique Performance Comparison...")
    plot_technique_comparison()
    print("✓ Complete!")
