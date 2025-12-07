"""
Platform Comparison: Bebop vs Solo
Compares performance between the two drone platforms
"""

import json
import glob
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def load_results_by_platform(results_dir='results/metrics'):
    """Load and organize results by drone platform"""
    result_files = glob.glob(str(Path(results_dir) / "*_results.json"))
    
    bebop_models = []
    solo_models = []
    
    for file in result_files:
        with open(file, 'r') as f:
            results = json.load(f)
        
        model_data = {
            'name': results['model_name'],
            'accuracy': results['test_results']['accuracy'] * 100,
            'inference_ms': results['test_results']['avg_inference_time_ms'],
            'qac': results['test_results']['qac'],
            'qact': results['test_results']['qact']
        }
        
        if model_data['name'].startswith('B-'):
            bebop_models.append(model_data)
        elif model_data['name'].startswith('S-'):
            solo_models.append(model_data)
    
    return bebop_models, solo_models

def plot_platform_comparison():
    """Create comprehensive platform comparison"""
    
    # Load data
    bebop_models, solo_models = load_results_by_platform()
    
    # Create figure with multiple subplots
    fig = plt.figure(figsize=(18, 10))
    gs = fig.add_gridspec(2, 3, hspace=0.3, wspace=0.3)
    
    # Subplot 1: Accuracy Comparison (Bar chart)
    ax1 = fig.add_subplot(gs[0, :2])
    
    bebop_names = [m['name'] for m in bebop_models]
    bebop_accs = [m['accuracy'] for m in bebop_models]
    solo_names = [m['name'] for m in solo_models]
    solo_accs = [m['accuracy'] for m in solo_models]
    
    x_bebop = np.arange(len(bebop_names))
    x_solo = np.arange(len(solo_names))
    
    width = 0.8
    
    bars1 = ax1.barh(x_bebop, bebop_accs, width, label='Bebop (20 classes)', 
                     color='#3A86FF', edgecolor='black', linewidth=1.5)
    bars2 = ax1.barh(x_solo + len(bebop_names) + 1, solo_accs, width, label='Solo (9 classes)', 
                     color='#FB5607', edgecolor='black', linewidth=1.5)
    
    # Add values on bars
    for bar, acc in zip(list(bars1) + list(bars2), bebop_accs + solo_accs):
        ax1.text(acc - 1.5, bar.get_y() + bar.get_height()/2, 
                f'{acc:.1f}%', ha='right', va='center', 
                fontweight='bold', fontsize=9, color='white')
    
    ax1.set_yticks(list(x_bebop) + list(x_solo + len(bebop_names) + 1))
    ax1.set_yticklabels(bebop_names + solo_names, fontsize=9)
    ax1.set_xlabel('Accuracy (%)', fontsize=12, fontweight='bold')
    ax1.set_title('Model Accuracy by Platform', fontsize=13, fontweight='bold')
    ax1.legend(loc='lower right', fontsize=10)
    ax1.grid(axis='x', alpha=0.3)
    ax1.set_xlim(80, 100)
    
    # Add separator line
    ax1.axhline(y=len(bebop_names) + 0.5, color='black', linestyle='--', linewidth=2, alpha=0.5)
    
    # Subplot 2: Statistics Summary
    ax2 = fig.add_subplot(gs[0, 2])
    ax2.axis('off')
    
    bebop_avg = np.mean(bebop_accs)
    bebop_std = np.std(bebop_accs)
    bebop_max = np.max(bebop_accs)
    bebop_min = np.min(bebop_accs)
    
    solo_avg = np.mean(solo_accs)
    solo_std = np.std(solo_accs)
    solo_max = np.max(solo_accs)
    solo_min = np.min(solo_accs)
    
    stats_text = f"""
    PLATFORM STATISTICS
    {'='*40}
    
    BEBOP (20 Classes)
    {'─'*40}
    Models: {len(bebop_models)}
    Mean Accuracy: {bebop_avg:.2f}%
    Std Dev: {bebop_std:.2f}%
    Best: {bebop_max:.2f}%
    Worst: {bebop_min:.2f}%
    Range: {bebop_max - bebop_min:.2f}%
    
    SOLO (9 Classes)
    {'─'*40}
    Models: {len(solo_models)}
    Mean Accuracy: {solo_avg:.2f}%
    Std Dev: {solo_std:.2f}%
    Best: {solo_max:.2f}%
    Worst: {solo_min:.2f}%
    Range: {solo_max - solo_min:.2f}%
    
    COMPARISON
    {'─'*40}
    Δ Mean: {solo_avg - bebop_avg:+.2f}%
    Solo performs {solo_avg - bebop_avg:.1f}% better
    (simpler problem: 9 vs 20 classes)
    """
    
    ax2.text(0.1, 0.95, stats_text, transform=ax2.transAxes, 
            fontsize=10, verticalalignment='top', family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
    
    # Subplot 3: Average Accuracy by Platform
    ax3 = fig.add_subplot(gs[1, 0])
    
    platforms = ['Bebop\n(20 classes)', 'Solo\n(9 classes)']
    averages = [bebop_avg, solo_avg]
    colors_bar = ['#3A86FF', '#FB5607']
    
    bars = ax3.bar(platforms, averages, color=colors_bar, edgecolor='black', linewidth=2, width=0.6)
    
    # Add value labels
    for bar, avg in zip(bars, averages):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{avg:.2f}%', ha='center', va='bottom', fontweight='bold', fontsize=12)
    
    ax3.set_ylabel('Average Accuracy (%)', fontsize=11, fontweight='bold')
    ax3.set_title('Average Performance by Platform', fontsize=12, fontweight='bold')
    ax3.set_ylim(80, 100)
    ax3.grid(axis='y', alpha=0.3)
    
    # Subplot 4: Accuracy Distribution
    ax4 = fig.add_subplot(gs[1, 1])
    
    violin_data = [bebop_accs, solo_accs]
    parts = ax4.violinplot(violin_data, positions=[0, 1], showmeans=True, showmedians=True)
    
    for i, pc in enumerate(parts['bodies']):
        pc.set_facecolor(colors_bar[i])
        pc.set_alpha(0.7)
        pc.set_edgecolor('black')
    
    ax4.set_xticks([0, 1])
    ax4.set_xticklabels(platforms)
    ax4.set_ylabel('Accuracy (%)', fontsize=11, fontweight='bold')
    ax4.set_title('Accuracy Distribution', fontsize=12, fontweight='bold')
    ax4.grid(axis='y', alpha=0.3)
    ax4.set_ylim(80, 100)
    
    # Subplot 5: Best Model per Platform
    ax5 = fig.add_subplot(gs[1, 2])
    ax5.axis('off')
    
    bebop_best = max(bebop_models, key=lambda x: x['accuracy'])
    solo_best = max(solo_models, key=lambda x: x['accuracy'])
    
    best_text = f"""
    BEST MODELS
    {'='*40}
    
    🏆 BEBOP CHAMPION
    {'─'*40}
    Model: {bebop_best['name']}
    Accuracy: {bebop_best['accuracy']:.2f}%
    QAC: {bebop_best['qac']:.4f}
    Inference: {bebop_best['inference_ms']:.3f} ms
    
    🏆 SOLO CHAMPION
    {'─'*40}
    Model: {solo_best['name']}
    Accuracy: {solo_best['accuracy']:.2f}%
    QAC: {solo_best['qac']:.4f}
    Inference: {solo_best['inference_ms']:.3f} ms
    
    🎯 OVERALL CHAMPION
    {'─'*40}
    {solo_best['name']}
    {solo_best['accuracy']:.2f}% Accuracy
    """
    
    ax5.text(0.1, 0.95, best_text, transform=ax5.transAxes,
            fontsize=10, verticalalignment='top', family='monospace',
            bbox=dict(boxstyle='round', facecolor='gold', alpha=0.8))
    
    # Overall title
    fig.suptitle('UAV Platform Comparison: Bebop vs Solo', 
                fontsize=16, fontweight='bold', y=0.98)
    
    # Save
    output_dir = Path('results/plots/comparisons')
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / 'platform_comparison_bebop_vs_solo.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Saved: {output_file}")
    
    plt.close()

if __name__ == "__main__":
    print("Generating Platform Comparison...")
    plot_platform_comparison()
    print("✓ Complete!")
