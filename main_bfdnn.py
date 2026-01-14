"""
Main Entry Point for BF-DNN (Blockchain-Federated Deep Neural Network)
Healthcare Anomaly Detection using Federated Learning with Blockchain Logging
"""

import matplotlib.pyplot as plt
import json
import numpy as np
from pathlib import Path
from datetime import datetime

from src.train_federated import run_simulation
from src.config import ExperimentConfig, DEFAULT_CONFIG
from src.blockchain_logger import get_blockchain_stats


def plot_results(history: dict, save_dir: str = "results") -> None:
    """
    Generate and save visualization plots for experiment results.
    
    Args:
        history: Dictionary containing training history.
        save_dir: Directory to save plots.
    """
    Path(save_dir).mkdir(exist_ok=True)
    
    rounds = history["round"]
    
    # Accuracy plot
    plt.figure(figsize=(10, 6))
    plt.plot(rounds, history["accuracy"], marker='o', linewidth=2, markersize=8, label='Accuracy')
    plt.title("BF-DNN Test Accuracy per Round", fontsize=14, fontweight='bold')
    plt.xlabel("Federated Learning Round", fontsize=12)
    plt.ylabel("Accuracy (%)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{save_dir}/accuracy.png", dpi=300, bbox_inches='tight')
    print(f"  [OK] Saved {save_dir}/accuracy.png")
    plt.close()
    
    # Communication cost plot
    plt.figure(figsize=(10, 6))
    plt.plot(rounds, history["comm_cost_mb"], marker='s', linewidth=2, markersize=8, 
             color='orange', label='Communication Cost')
    plt.title("Communication Cost per Round", fontsize=14, fontweight='bold')
    plt.xlabel("Federated Learning Round", fontsize=12)
    plt.ylabel("Communication Cost (MB)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{save_dir}/comm_cost.png", dpi=300, bbox_inches='tight')
    print(f"  [OK] Saved {save_dir}/comm_cost.png")
    plt.close()
    
    # Multi-metric plot
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Accuracy
    axes[0, 0].plot(rounds, history["accuracy"], marker='o', linewidth=2, color='blue')
    axes[0, 0].set_title("Accuracy", fontweight='bold')
    axes[0, 0].set_xlabel("Round")
    axes[0, 0].set_ylabel("Accuracy (%)")
    axes[0, 0].grid(True, alpha=0.3)
    
    # Precision
    axes[0, 1].plot(rounds, history["precision"], marker='s', linewidth=2, color='green')
    axes[0, 1].set_title("Precision", fontweight='bold')
    axes[0, 1].set_xlabel("Round")
    axes[0, 1].set_ylabel("Precision (%)")
    axes[0, 1].grid(True, alpha=0.3)
    
    # Recall
    axes[1, 0].plot(rounds, history["recall"], marker='^', linewidth=2, color='red')
    axes[1, 0].set_title("Recall", fontweight='bold')
    axes[1, 0].set_xlabel("Round")
    axes[1, 0].set_ylabel("Recall (%)")
    axes[1, 0].grid(True, alpha=0.3)
    
    # Loss
    axes[1, 1].plot(rounds, history["loss"], marker='d', linewidth=2, color='purple')
    axes[1, 1].set_title("Loss", fontweight='bold')
    axes[1, 1].set_xlabel("Round")
    axes[1, 1].set_ylabel("Loss")
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.suptitle("BF-DNN Training Metrics", fontsize=16, fontweight='bold', y=0.995)
    plt.tight_layout()
    plt.savefig(f"{save_dir}/metrics_overview.png", dpi=300, bbox_inches='tight')
    print(f"  [OK] Saved {save_dir}/metrics_overview.png")
    plt.close()
    
    # Communication cost over time (cumulative)
    cumulative_comm = np.cumsum(history["comm_cost_mb"])
    plt.figure(figsize=(10, 6))
    plt.plot(rounds, cumulative_comm, marker='o', linewidth=2, markersize=8, 
             color='darkred', label='Cumulative Communication Cost')
    plt.title("Cumulative Communication Cost", fontsize=14, fontweight='bold')
    plt.xlabel("Federated Learning Round", fontsize=12)
    plt.ylabel("Cumulative Cost (MB)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{save_dir}/cumulative_comm_cost.png", dpi=300, bbox_inches='tight')
    print(f"  [OK] Saved {save_dir}/cumulative_comm_cost.png")
    plt.close()


def save_experiment_report(history: dict, config: ExperimentConfig, save_dir: str = "results") -> None:
    """
    Save a comprehensive experiment report.
    
    Args:
        history: Dictionary containing training history.
        config: Experiment configuration.
        save_dir: Directory to save report.
    """
    Path(save_dir).mkdir(exist_ok=True)
    
    # Get blockchain statistics
    blockchain_stats = get_blockchain_stats()
    
    report = {
        "experiment_info": {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "description": "BF-DNN Federated Learning with Blockchain Logging"
        },
        "configuration": {
            "num_clients": config.num_clients,
            "rounds": config.rounds,
            "epochs_per_client": config.epochs_per_client,
            "batch_size": config.batch_size,
            "num_samples": config.num_samples,
            "test_samples": config.test_samples,
            "anomaly_ratio": config.anomaly_ratio,
            "seed": config.seed
        },
        "results": {
            "final_accuracy": history["accuracy"][-1] if history["accuracy"] else 0.0,
            "final_precision": history["precision"][-1] if history["precision"] else 0.0,
            "final_recall": history["recall"][-1] if history["recall"] else 0.0,
            "final_loss": history["loss"][-1] if history["loss"] else 0.0,
            "best_accuracy": max(history["accuracy"]) if history["accuracy"] else 0.0,
            "total_comm_cost_mb": sum(history["comm_cost_mb"]) if history["comm_cost_mb"] else 0.0,
            "avg_round_time": np.mean(history["round_time"]) if history["round_time"] else 0.0
        },
        "blockchain_stats": blockchain_stats,
        "full_history": history
    }
    
    # Save JSON report
    report_path = f"{save_dir}/experiment_report.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"  [OK] Saved {report_path}")
    
    # Save human-readable summary
    summary_path = f"{save_dir}/experiment_summary.txt"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("BF-DNN Experiment Summary\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Timestamp: {report['experiment_info']['timestamp']}\n\n")
        f.write("Configuration:\n")
        for key, value in report["configuration"].items():
            f.write(f"  - {key}: {value}\n")
        f.write("\nResults:\n")
        for key, value in report["results"].items():
            if isinstance(value, float):
                f.write(f"  - {key}: {value:.4f}\n")
            else:
                f.write(f"  - {key}: {value}\n")
        f.write("\nBlockchain Statistics:\n")
        for key, value in blockchain_stats.items():
            f.write(f"  - {key}: {value}\n")
    print(f"  [OK] Saved {summary_path}")


def main():
    """Main execution function."""
    print("\n" + "=" * 60)
    print("BF-DNN: Blockchain-Federated Deep Neural Network")
    print("Healthcare Anomaly Detection System")
    print("=" * 60 + "\n")
    
    # Use default configuration (can be modified here)
    config = DEFAULT_CONFIG
    
    # Run federated learning simulation
    history = run_simulation(
        num_clients=config.num_clients,
        rounds=config.rounds,
        epochs_per_client=config.epochs_per_client,
        batch_size=config.batch_size,
        dataset_type=config.dataset_type,
        num_samples=config.num_samples,
        test_samples=config.test_samples,
        test_ratio=config.test_ratio,
        anomaly_ratio=config.anomaly_ratio,
        mitbih_data_dir=config.mitbih_data_dir,
        mitbih_records=config.mitbih_records,
        seed=config.seed
    )
    
    # Save results
    print("\n" + "=" * 60)
    print("Saving Results...")
    print("=" * 60)
    
    Path("results").mkdir(exist_ok=True)
    
    # Save history JSON
    with open("results/history.json", "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)
    print("  [OK] Saved results/history.json")
    
    # Generate plots
    print("\nGenerating visualizations...")
    plot_results(history, save_dir="results")
    
    # Save comprehensive report
    print("\nGenerating experiment report...")
    save_experiment_report(history, config, save_dir="results")
    
    # Final summary
    print("\n" + "=" * 60)
    print("Experiment Complete!")
    print("=" * 60)
    print(f"Final Accuracy: {history['accuracy'][-1]:.2f}%")
    print(f"Final Precision: {history['precision'][-1]:.2f}%")
    print(f"Final Recall: {history['recall'][-1]:.2f}%")
    print(f"Total Communication Cost: {sum(history['comm_cost_mb']):.2f} MB")
    print("\nCheck the following directories for outputs:")
    print("  - results/ : Visualizations and reports")
    print("  - blockchain/ : Blockchain log file")
    print("  - models/ : Saved model weights")
    print("=" * 60 + "\n")


if __name__ == '__main__':
    main()

