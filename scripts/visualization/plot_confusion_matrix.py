"""
Visualize confusion matrix for trained models
"""
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import argparse
from pathlib import Path

def plot_confusion_matrix(model_name, results_dir='results/metrics', output_dir='results/plots/confusion_matrices'):
    """Plot and save confusion matrix"""
    
    # Load results
    results_file = Path(results_dir) / f"{model_name}_results.json"
    with open(results_file, 'r') as f:
        results = json.load(f)
    
    conf_matrix = np.array(results['test_results']['confusion_matrix'])
    accuracy = results['test_results']['accuracy']
    
    # Normalize to percentages
    conf_matrix_pct = conf_matrix.astype('float') / conf_matrix.sum(axis=1)[:, np.newaxis] * 100
    
    # Plot
    plt.figure(figsize=(16, 14))
    sns.heatmap(
        conf_matrix_pct, 
        annot=True, 
        fmt='.1f', 
        cmap='Blues',
        cbar_kws={'label': 'Percentage (%)'},
        square=True
    )
    
    plt.title(f'Confusion Matrix - {model_name}\nAccuracy: {accuracy*100:.2f}%', 
              fontsize=16, fontweight='bold')
    plt.xlabel('Predicted Class', fontsize=12)
    plt.ylabel('True Class', fontsize=12)
    plt.tight_layout()
    
    # Save
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    save_file = output_path / f"{model_name}_confusion_matrix.png"
    plt.savefig(save_file, dpi=300, bbox_inches='tight')
    print(f"[OK] Saved: {save_file}")
    plt.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', type=str, required=True, help='Model name')
    args = parser.parse_args()
    
    plot_confusion_matrix(args.model)