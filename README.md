# Dual-Validation Framework for Aging Biomarker Discovery

**Reference Implementation for Scientific Reproducibility**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
[![License: RUO](https://img.shields.io/badge/License-Research%20Use%20Only-yellow.svg)](LICENSE)

This repository contains a **reference implementation** of the dual-validation framework described in:

> **Standardized dual-validation with automated evidence packs for translation-ready aging biomarkers**  
> Douglas Jamieson  
> bioRxiv 2025. DOI: [to be added upon publication]

## Important: Purpose and Scope of This Repository

### What This Repository Contains

This reference implementation demonstrates the **core conceptual framework** of dual-validation methodology for aging biomarker discovery. It provides:

- Complete working code demonstrating the dual-validation approach
- Clear documentation explaining each validation branch and integration step
- Example workflows showing how statistical and ML validation branches combine
- Synthetic data generation for demonstration when real databases are unavailable
- Educational comments explaining the thinking behind design decisions

### What This Repository Does NOT Contain

This is a **tutorial/reference implementation** designed for scientific reproducibility and understanding. It intentionally uses simplified parameters and streamlined logic to make the methodology accessible. This repository does not include:

- Production-optimized hyperparameters derived from systematic Bayesian optimization
- Advanced preprocessing pipelines with batch effect correction algorithms
- Automated evidence pack generation infrastructure (bootstrap CIs, calibration, drift monitoring)
- Multi-cohort harmonization procedures
- Governance automation and regulatory documentation systems
- Performance-optimized code for large-scale deployment

### Why This Distinction Matters

The aging biomarker research field faces a critical **standardization gap** preventing clinical translation. Our goal is to advance the field through transparent methodology while maintaining competitive advantages that enable sustainable commercialization.

By providing this reference implementation, we enable:

- **Reproducibility**: Researchers can verify our published findings and understand the dual-validation concept
- **Education**: Graduate students and research teams can learn the methodology
- **Collaboration**: Potential partners can evaluate the approach conceptually
- **Scientific Progress**: The field benefits from standardized validation methodology

At the same time, production implementations with optimized parameters, advanced features, and governance automation represent years of engineering refinement and remain available through partnership arrangements to support our mission of bringing validated aging biomarkers to clinical translation.

## Patent Protection

The core dual-validation methodology is protected by pending U.S. Patent Application. This reference implementation is provided under Research Use Only (RUO) terms for academic reproducibility purposes. 

For licensing inquiries, partnership opportunities, or access to production implementations:
- **Contact**: info@compaiance.com
- **Company**: CompAIance LLC, College Park, Maryland, USA

## Scientific Background

### The Standardization Problem

The October 2025 Biomarkers of Aging Conference at Harvard Medical School identified **lack of standardized validation** as the defining barrier to clinical translation of longevity interventions. Despite advances in discovery methods, the field lacks systematic validation infrastructure.

Current approaches suffer from three critical gaps:

1. **High false discovery rates**: Single-method approaches (either statistics or machine learning alone) produce 81-86% false discovery proportions when validated against multi-database ground truth
2. **Non-reproducible manual tuning**: Parameter selection varies across laboratories, preventing multi-institution coordination
3. **Missing governance infrastructure**: Comprehensive documentation requires months of manual work, creating bottlenecks for regulatory progression

### The Dual-Validation Solution

Our framework addresses these challenges through:

- **Dual-validation architecture**: Requires agreement between independent statistical and machine learning validation branches before biomarker selection
- **Systematic optimization**: Bayesian methods tune parameters reproducibly (R1 implementation)
- **Automated governance**: Evidence packs with bootstrap CIs, calibration curves, and drift monitoring enable standardized documentation (R1 implementation)

Published validation demonstrates:
- **59.2% observed FDP** (vs 85.8% statistical-only, 81.4% ML-only)
- **27.3% relative FDP reduction** compared to best single-method approach
- **119% precision improvement** (from 0.186 to 0.408)
- **O(n log n) computational complexity** enabling scalability

## Installation

### Requirements

- Python 3.8 or higher
- pip package manager

### Setup

```bash
# Clone the repository
git clone https://github.com/CompAIance/dual-validation-reference.git
cd dual-validation-reference

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

### Using Synthetic Data (Demonstration)

The reference implementation can generate synthetic data to demonstrate the methodology:

```python
from dual_validation_reference import run_dual_validation_pipeline

# Run with synthetic data (automatically generated)
results_df, metrics = run_dual_validation_pipeline()
```

### Using Real Aging Databases

To reproduce published results using real NIH and open-access databases:

1. **Download aging biomarker databases**:
   - GenAge Human Aging Genes: https://genomics.senescence.info/genes/
   - GenDR Dietary Restriction: https://genomics.senescence.info/diet/
   - Human Ageing Genomic Resources: https://genomics.senescence.info/
   - Aging signatures from published literature

2. **Place data files in the `./data/` directory**:
   ```
   data/
   ├── genage_human.csv
   ├── gendr.csv
   ├── longevity_genes.csv
   └── aging_signatures.csv
   ```

3. **Run the pipeline**:
   ```python
   from dual_validation_reference import run_dual_validation_pipeline
   
   results_df, metrics = run_dual_validation_pipeline(
       data_dir='./data',
       output_dir='./output'
   )
   ```

## Methodology Overview

### Architecture

The dual-validation framework implements two independent validation branches:

#### Statistical Validation Branch
- Differential expression analysis with FDR control
- Effect size quantification (Cohen's d)
- Multiple testing correction (Benjamini-Hochberg)
- Pathway enrichment analysis (production versions)

#### Machine Learning Validation Branch
- Random Forest ensemble prediction
- Cross-validated feature importance
- Out-of-fold predictions to prevent overfitting
- Advanced attribution methods (production versions)

#### Integration
Biomarkers must satisfy BOTH branches to receive high dual-validation confidence scores. This AND-gate logic reduces false discoveries from:
- Statistical artifacts (linear assumption violations)
- ML artifacts (overfitting to technical batch effects)

### Parameters in Reference Implementation

This reference implementation uses **simplified parameters for pedagogical clarity**:

| Component | Reference Value | Production Approach |
|-----------|----------------|---------------------|
| Branch weights | wstat=0.5, wml=0.5 (equal) | Optimized via Bayesian optimization |
| RF n_estimators | 100 | Systematic hyperparameter tuning |
| RF max_depth | 8 | Optimized with performance guards |
| Cross-validation | 3 folds | 5 folds with grouped CV |
| Preprocessing | Basic normalization | Advanced batch correction |

**Note**: The equal weighting (0.5, 0.5) demonstrates dual-validation concept. Production implementations optimize these weights systematically to minimize false discovery proportion on external validation sets.

The reference implementation is separate from the patent-specified database evidence weights (0.3, 0.2, 0.15, 0.15, 0.1, 0.1) which combine different biological evidence sources and are used as specified in both reference and production versions.

## Validation Results

When validated against 197 genes confirmed in multiple independent databases:

| Method | Selected | True Pos | False Pos | Precision | Recall | Obs. FDP | AUC |
|--------|----------|----------|-----------|-----------|--------|----------|-----|
| Statistical-only | 1,387 | 197 | 1,190 | 0.142 | 1.000 | 85.8% | 0.500 |
| ML-only | 478 | 89 | 389 | 0.186 | 0.452 | 81.4% | 0.678 |
| **Dual-validation** | **218** | **89** | **129** | **0.408** | **0.452** | **59.2%** | **0.678** |

**Key improvements**:
- 27.3% relative FDP reduction vs ML-only baseline
- 119% precision improvement (more than doubled)
- Maintained discriminative ability (AUC) while dramatically improving precision

## Output Files

The pipeline generates:

```
output/
├── dual_validation_results.csv      # Complete gene-level results
│   ├── gene_symbol                  # Gene identifier
│   ├── database_count               # Number of databases containing gene
│   ├── is_multi_db_confirmed        # Ground truth label
│   ├── statistical_score            # Statistical validation score
│   ├── ml_score                     # ML validation score
│   ├── dual_validation_score        # Combined dual-validation score
│   ├── dual_validated               # Binary dual-validation classification
│   └── biomarker_confidence         # Ranked confidence score
│
└── performance_metrics.json         # Validation performance metrics
    ├── Statistical-only             # Performance of stats-only approach
    ├── ML-only                      # Performance of ML-only approach
    └── Dual-validation              # Performance of dual-validation approach
```

## Advanced Usage

### Custom Parameters

You can explore different branch weighting schemes:

```python
from dual_validation_reference import (
    load_aging_databases,
    add_expression_features,
    statistical_validation,
    ml_validation,
    compute_dual_validation_score
)

# Load and prepare data
df = load_aging_databases('./data')
df = add_expression_features(df)

# Run validation branches
ml_features = ['GenAge_present', 'GenDR_present', 'Longevity_present', 
               'Signatures_present', 'mean_expression', 'age_correlation']
df = statistical_validation(df)
df = ml_validation(df, features_for_ml=ml_features)

# Try different weight combinations
df = compute_dual_validation_score(df, w_stat=0.6, w_ml=0.4)
```

### Integration with External Data

To integrate your own expression data or biomarker databases:

```python
# Load your expression matrix
expression_data = pd.read_csv('my_expression_data.csv', index_col=0)

# Integrate with reference implementation
df = load_aging_databases('./data')
df = add_expression_features(df, expression_data=expression_data)
# Continue with validation pipeline...
```

## Development Roadmap

This reference implementation demonstrates the **proof-of-concept (PoC)** dual-validation framework. Our development roadmap includes:

### Release 1 (R1) - In Active Development (Target: January 2026)
- Systematic Bayesian optimization of branch weights
- Bootstrap confidence intervals (1,000 iterations)
- Temperature-scaled calibration with ECE monitoring
- Population Stability Index (PSI) drift detection
- Automated evidence pack generation (JSON + PDF)

### Release 2 (R2) - Planning Phase
- Multi-objective Bayesian optimization with runtime guards
- Learned integration meta-learners with monotonic constraints
- Selection-FDR control for feature selection
- Multi-cohort harmonization procedures

### Release 3 (R3) - Clinical Translation
- Individualized treatment effect estimation
- Learning-to-rank frameworks with safety priors
- Intervention recommendation capabilities

## Production Implementations

For access to production implementations with:
- Optimized hyperparameters from systematic Bayesian optimization
- Automated evidence pack generation for regulatory documentation
- Multi-cohort validation with drift monitoring
- Advanced batch effect correction algorithms
- Performance-optimized scalable infrastructure

**Contact**: info@compaiance.com

Production implementations are available through:
- **Academic partnerships**: Collaborative research agreements
- **Pharmaceutical partnerships**: Discovery platform licensing
- **Technology platforms**: Integration and customization services
- **Consulting services**: Custom validation pipeline development

## Citing This Work

If you use this reference implementation or the dual-validation methodology in your research, please cite:

```bibtex
@article{jamieson2025dualvalidation,
  title={Standardized dual-validation with automated evidence packs for translation-ready aging biomarkers},
  author={Jamieson, Douglas},
  journal={bioRxiv},
  year={2025},
  doi={[to be added upon publication]}
}
```

## License

This reference implementation is provided under **Research Use Only (RUO)** terms.

### Permitted Uses
- Academic research and education
- Scientific reproducibility verification
- Concept evaluation for potential collaboration

### Restricted Uses
- Commercial deployment without licensing agreement
- Integration into commercial products or services
- Clinical decision-making or diagnostic use

For licensing inquiries: info@compaiance.com

## Contributing

While this is a reference implementation maintained primarily for reproducibility, we welcome:

- **Bug reports**: If you find issues in the reference implementation
- **Documentation improvements**: Clearer explanations or additional examples
- **Educational enhancements**: Tutorials or teaching materials

For substantial methodological contributions or production-level enhancements, please contact us about partnership opportunities.

## Acknowledgments

The author thanks:
- The 2025 Biomarkers of Aging Conference organizers for articulating standardization challenges
- NIH GenAge, GenDR, and Human Ageing Genomic Resources teams for maintaining open-access databases
- The aging research community for ongoing discussions about validation methodology

## Support and Contact

- **Technical questions about reference implementation**: Open an issue on GitHub
- **Partnership inquiries**: info@compaiance.com
- **Licensing questions**: info@compaiance.com
- **Company website**: [to be added]

## Disclaimer

**RESEARCH USE ONLY**: All methods and biomarker candidates described herein are for research purposes only and not intended for clinical decision-making. Diagnostic applications require prospective validation, regulatory approval, and appropriate clinical oversight.

---

**CompAIance LLC** | College Park, Maryland, USA | info@compaiance.com
