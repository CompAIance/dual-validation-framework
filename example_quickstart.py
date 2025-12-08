"""
Quick Start Example for Dual-Validation Framework

This script demonstrates the simplest way to run the dual-validation pipeline.
It will use synthetic data if real aging databases are not available.

Usage:
    python example_quickstart.py
"""

from dual_validation_reference import run_dual_validation_pipeline
import pandas as pd

def main():
    """
    Run a complete dual-validation analysis with minimal setup.
    
    This example will:
    1. Load aging biomarker databases (or generate synthetic data for demonstration)
    2. Run statistical validation branch
    3. Run machine learning validation branch
    4. Compute dual-validation scores
    5. Evaluate performance against multi-database ground truth
    6. Save results to ./output/ directory
    """
    
    print("\n" + "="*70)
    print("DUAL-VALIDATION FRAMEWORK - QUICK START EXAMPLE")
    print("="*70 + "\n")
    
    # Run the complete pipeline
    # This function handles everything and will use synthetic data if real data unavailable
    results_df, performance_metrics = run_dual_validation_pipeline(
        data_dir='./data',      # Directory with real aging databases (optional)
        output_dir='./output'   # Where to save results
    )
    
    # Display some key results
    print("\n" + "="*70)
    print("KEY RESULTS SUMMARY")
    print("="*70 + "\n")
    
    # Show top-ranked dual-validated biomarkers
    top_biomarkers = results_df[results_df['dual_validated'] == 1].nlargest(10, 'dual_validation_score')
    
    print("Top 10 Dual-Validated Biomarkers:")
    print("-" * 70)
    for idx, row in top_biomarkers.iterrows():
        print(f"  {row['gene_symbol']:15s} | Score: {row['dual_validation_score']:.3f} | "
              f"Databases: {row['database_count']}")
    
    # Show performance comparison
    print("\n" + "="*70)
    print("PERFORMANCE COMPARISON")
    print("="*70 + "\n")
    
    print("Validation Method         | Precision | Recall | Obs. FDP | AUC")
    print("-" * 70)
    for method, metrics in performance_metrics.items():
        print(f"{method:24s} | {metrics['precision']:8.3f} | "
              f"{metrics['recall']:6.3f} | {metrics['observed_fdp']:7.1%} | "
              f"{metrics['auc']:5.3f}")
    
    print("\n" + "="*70)
    print("RESULTS INTERPRETATION")
    print("="*70 + "\n")
    
    dual_metrics = performance_metrics['Dual-validation']
    ml_metrics = performance_metrics['ML-only']
    
    fdp_reduction = ((ml_metrics['observed_fdp'] - dual_metrics['observed_fdp']) / 
                     ml_metrics['observed_fdp'] * 100)
    
    precision_improvement = ((dual_metrics['precision'] - ml_metrics['precision']) / 
                             ml_metrics['precision'] * 100)
    
    print(f"Dual-validation achieved:")
    print(f"  • {fdp_reduction:.1f}% relative FDP reduction vs ML-only baseline")
    print(f"  • {precision_improvement:.1f}% precision improvement vs ML-only baseline")
    print(f"  • {dual_metrics['true_positives']} true positives identified")
    print(f"  • {dual_metrics['false_positives']} false positives (vs {ml_metrics['false_positives']} for ML-only)")
    
    print("\n" + "="*70)
    print("OUTPUT FILES")
    print("="*70 + "\n")
    print("Results saved to:")
    print("  • ./output/dual_validation_results.csv      (complete gene-level data)")
    print("  • ./output/performance_metrics.json         (validation metrics)")
    
    print("\n" + "="*70)
    print("NEXT STEPS")
    print("="*70 + "\n")
    print("1. Review the output files in ./output/ directory")
    print("2. Examine top-ranked biomarkers in dual_validation_results.csv")
    print("3. Check performance_metrics.json for detailed validation metrics")
    print("4. See README.md for advanced usage and customization options")
    print("\nFor questions: info@compaiance.com")
    print("="*70 + "\n")


if __name__ == "__main__":
    """
    Entry point for quick start example.
    
    Simply run: python example_quickstart.py
    
    The script will automatically:
    - Create necessary output directories
    - Generate synthetic data if real databases aren't available
    - Run the complete dual-validation pipeline
    - Display results and save to files
    """
    main()
