"""
Speed vs Accuracy Tradeoff Analysis
Scatter plot showing inference time vs accuracy
Identifies Pareto optimal models
"""

import json
import glob
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def load_all_metrics(results_dir='results/metrics'):
    """Load all model metrics"""
    result_files = glob.glob(str(Path(results_dir) / "*_results.json"))
    
    models_data = []
    for file in result_files:
        with open(file, 'r') as f:
            results = json.load(f)
        
        models_data.append({
            'name': results['model_name'],
            'accuracy': results['test_results']['accuracy'] * 100,
            'inference_ms': results['test_results']['avg_inference_time_ms'],
            'qact': results['test_results']['qact']
        })
    
    return models_data

def get_technique_marker(model_name):
    """Get marker style based on technique"""
    if 'DWT' in model_name:
        return 'o', '#2E86AB', 'DWT'
    elif 'FFT' in model_name:
        return 's', '#A23B72', 'FFT'
    elif 'EMD' in model_name:
        return '^', '#F18F01', 'EMD'
    elif 'NORM' in model_name:
        return 'D', '#C73E1D', 'Normalized'
    else:
        return 'p', '#6A994E', 'Other'

def is_pareto_optimal(point, all_points):
    """Check if a point is Pareto optimal (minimize time, maximize accuracy)"""
    for other in all_points:
        if other != point:
            # Other point dominates if it has lower time AND higher accuracy
            if other['inference_ms'] <= point['inference_ms'] and other['accuracy'] >= point['accuracy']:
                if other['inference_ms'] < point['inference_ms'] or other['accuracy'] > point['accuracy']:
                    return False
    return True

def plot_speed_accuracy_tradeoff():
    """Create scatter plot of inference time vs accuracy"""
    
    # Load data
    models_data = load_all_metrics()
    
    # Create figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    
    # Plot 1: Scatter plot with annotations
    for model in models_data:
        marker, color, technique = get_technique_marker(model['name'])
        ax1.scatter(model['inference_ms'], model['accuracy'], 
                   s=200, marker=marker, c=color, edgecolors='black', 
                   linewidths=2, alpha=0.8, label=technique)
    
    # Remove duplicate labels
    handles, labels = ax1.get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    ax1.legend(by_label.values(), by_label.keys(), 
              loc='lower right', fontsize=11, framealpha=0.9)
    
    # Annotate points
    for model in models_data:
        # Only annotate best models or interesting outliers
        if model['accuracy'] > 99.0 or model['inference_ms'] > 0.0025:
            ax1.annotate(model['name'], 
                        xy=(model['inference_ms'], model['accuracy']),
                        xytext=(5, 5), textcoords='offset points',
                        fontsize=8, alpha=0.7,
                        bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.3))
    
    # Styling
    ax1.set_xlabel('Inference Time (ms)', fontsize=13, fontweight='bold')
    ax1.set_ylabel('Accuracy (%)', fontsize=13, fontweight='bold')
    ax1.set_title('Speed vs Accuracy Tradeoff', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.set_ylim(82, 100.5)
    
    # Add real-time threshold line
    ax1.axvline(x=2.0, color='red', linestyle='--', linewidth=2, 
               alpha=0.5, label='Real-time threshold (2ms)')
    
    # Plot 2: Pareto frontier analysis
    # Find Pareto optimal points
    pareto_points = [m for m in models_data if is_pareto_optimal(m, models_data)]
    pareto_points.sort(key=lambda x: x['inference_ms'])
    
    # Plot all points
    for model in models_data:
        marker, color, technique = get_technique_marker(model['name'])
        is_pareto = model in pareto_points
        ax2.scatter(model['inference_ms'], model['accuracy'],
                   s=250 if is_pareto else 150,
                   marker=marker, c=color, 
                   edgecolors='gold' if is_pareto else 'black',
                   linewidths=3 if is_pareto else 1.5,
                   alpha=1.0 if is_pareto else 0.4,
                   zorder=3 if is_pareto else 2)
    
    # Draw Pareto frontier
    if len(pareto_points) > 1:
        pareto_x = [p['inference_ms'] for p in pareto_points]
        pareto_y = [p['accuracy'] for p in pareto_points]
        ax2.plot(pareto_x, pareto_y, 'r--', linewidth=2, alpha=0.6, 
                label='Pareto Frontier', zorder=1)
    
    # Annotate Pareto optimal points
    for model in pareto_points:
        ax2.annotate(model['name'],
                    xy=(model['inference_ms'], model['accuracy']),
                    xytext=(8, 8), textcoords='offset points',
                    fontsize=9, fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.4', facecolor='gold', 
                             edgecolor='black', linewidth=2, alpha=0.8),
                    arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0.2',
                                  color='black', linewidth=1.5))
    
    ax2.set_xlabel('Inference Time (ms)', fontsize=13, fontweight='bold')
    ax2.set_ylabel('Accuracy (%)', fontsize=13, fontweight='bold')
    ax2.set_title('Pareto Frontier Analysis\n(Optimal Speed/Accuracy Tradeoffs)', 
                 fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3, linestyle='--')
    ax2.set_ylim(82, 100.5)
    ax2.legend(loc='lower right', fontsize=10)
    
    # Add recommendations box
    best_acc = max(models_data, key=lambda x: x['accuracy'])
    fastest = min(models_data, key=lambda x: x['inference_ms'])
    
    rec_text = f"""RECOMMENDATIONS
    
Best Accuracy:
  {best_acc['name']}
  {best_acc['accuracy']:.2f}% @ {best_acc['inference_ms']:.3f}ms
  
Fastest:
  {fastest['name']}
  {fastest['accuracy']:.2f}% @ {fastest['inference_ms']:.3f}ms
  
Pareto Optimal: {len(pareto_points)} models
(Best accuracy/speed tradeoffs)
    """
    
    ax2.text(0.02, 0.02, rec_text, transform=ax2.transAxes,
            fontsize=9, verticalalignment='bottom', family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))
    
    # Overall title
    fig.suptitle('Inference Speed vs Accuracy Analysis - All 13 Models',
                fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    
    # Save
    output_dir = Path('results/plots/comparisons')
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / 'speed_accuracy_tradeoff.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_file}")
    
    # Print Pareto optimal models
    print(f"\n🏆 Pareto Optimal Models ({len(pareto_points)}):")
    for i, model in enumerate(pareto_points, 1):
        print(f"  {i}. {model['name']}: {model['accuracy']:.2f}% @ {model['inference_ms']:.3f}ms")
    
    plt.close()

if __name__ == "__main__":
    print("Generating Speed vs Accuracy Tradeoff Analysis...")
    plot_speed_accuracy_tradeoff()
    print("✓ Complete!")
