# Dual-Validation Biomarker Discovery Framework

**Reference Implementation for Manuscript #2**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17859441.svg)](https://doi.org/10.5281/zenodo.17859441)

---

## Overview

This repository contains a reference implementation of the dual-validation framework for aging biomarker discovery with orthogonal feature architecture, as described in:

**Jamieson, D. (2026).** "Dual-Validation Biomarker Discovery with Orthogonal Feature Architecture Achieves Sub-25% False Discovery Rates in Aging Research." *bioRxiv* (preprint).

---

## Key Results

The dual-validation framework achieved **false discovery proportions of 9.06–23.35%** across three operating modes in 5-fold cross-validation:

| Operating Mode | Mean FDP | Std Dev | Recall | Use Case |
|----------------|----------|---------|--------|----------|
| **Very-Conservative** | 9.06% | ±8.59% | 0.07 | High-stakes validation |
| **Conservative** | 17.61% | ±7.96% | 0.10 | Exploratory research |
| **Balanced** | 23.35% | ±6.18% | 0.12 | Hypothesis generation |

These results represent **71–89% relative improvement** over literature-reported single-method baselines (81–86% FDP) under comparable multi-database validation settings.

---

## Methodology

### Dual-Validation Architecture

The framework integrates two independent validation branches:

1. **Statistical Branch**
   - HAGR-derived evidence (GenAge, GenDR, HAGR, aging expression signatures)
   - 2,437 genes with database coverage scores
   - Provenance firewall prevents tautological signal

2. **Machine Learning Branch**
   - Random Forest classifier with 13 orthogonal biological features
   - PPI network topology (STRING degree, betweenness, clustering)
   - Genetic constraint metrics (gnomAD LOEUF, pLI)
   - Expression breadth and tissue-specificity (GTEx V8)
   - **Feature firewall:** 89.4% orthogonal, 3.6% from GWAS Catalog, GTEx disabled

### Fusion Strategy

**Product-of-Experts (PoE) Integration**
- Primary fusion method
- Multiplicative combination of branch posteriors
- Three operating modes optimized for different precision-recall trade-offs
- Isotonic regression calibration + split-conformal abstention

### External Validation

- **670 validated aging genes** from five independent sources:
  - DrugAge (177 genes): Lifespan-extending interventions
  - CellAge (250 genes): Senescence-associated genes
  - GenAge (307 genes): Curated aging genes
  - LongevityMap (358 genes): Human longevity associations
  - ITP (104 genes): Interventions Testing Program validated targets

- **2,437-gene candidate universe** from merged aging databases

### Cross-Validation Protocol

- **5-fold stratified cross-validation**
- Nested optimization (train 60% / validation 20% / test 20%)
- Leakage-safe preprocessing (fitted on training folds only)
- Fixed random seed (42) for reproducibility

---

## Repository Structure

```
dual-validation-framework/
├── README.md                           # This file
├── LICENSE                             # Research use license
├── CITATION.cff                        # Citation metadata
├── requirements.txt                    # Python dependencies
├── .gitignore                          # Git ignore rules
├── data/
│   ├── README.md                       # Data documentation
│   ├── external_validation_labels.csv  # 670 validated genes (5 sources)
│   ├── gene_universe.csv               # 2,437 candidate genes
│   └── orthogonal_features.csv         # 13 biological features per gene
├── src/
│   ├── __init__.py
│   ├── dual_validation.py              # Core framework
│   ├── statistical_branch.py           # HAGR evidence scoring
│   ├── ml_branch.py                    # Random Forest classifier
│   ├── poe_fusion.py                   # Product-of-experts integration
│   ├── operating_modes.py              # Mode definitions
│   ├── cross_validation.py             # 5-fold CV protocol
│   ├── calibration.py                  # Isotonic regression + conformal
│   └── feature_firewall.py             # Leakage prevention
├── config/
│   ├── feature_firewall.json           # Orthogonality constraints
│   ├── operating_modes.json            # Mode parameters
│   └── hyperparameters.json            # ML hyperparameters
├── scripts/
│   ├── reproduce_manuscript_results.py # Reproduce all figures/tables
│   ├── run_cross_validation.py         # Run full CV pipeline
│   └── generate_evidence_pack.py       # Create governance artifacts
└── results/
    ├── cv_performance.json             # Cross-validation results
    ├── operating_mode_analysis.json    # Mode-specific performance
    └── evidence_pack/                  # Governance artifacts
        ├── data_provenance.json
        ├── model_card.json
        ├── feature_attribution.json
        └── calibration_diagnostics.json
```

---

## Installation

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Setup

```bash
# Clone repository
git clone https://github.com/CompAIance/dual-validation-framework.git
cd dual-validation-framework

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## Quick Start

### Basic Usage

```python
from src.dual_validation import DualValidationFramework

# Initialize framework with very-conservative mode
framework = DualValidationFramework(
    mode='very_conservative',
    random_seed=42
)

# Load data
framework.load_data(
    gene_universe='data/gene_universe.csv',
    external_labels='data/external_validation_labels.csv',
    orthogonal_features='data/orthogonal_features.csv'
)

# Run 5-fold cross-validation
results = framework.cross_validate(n_folds=5)

# Display results
print(f"Mean FDP: {results['mean_fdp']:.2%} ± {results['std_fdp']:.2%}")
print(f"Mean Recall: {results['mean_recall']:.3f}")
print(f"Call Budget: {results['mean_calls']:.1f} genes")
```

### Running Cross-Validation for All Modes

```bash
# Run complete cross-validation pipeline
python scripts/run_cross_validation.py \
    --modes very_conservative conservative balanced \
    --n-folds 5 \
    --output-dir results/

# Generate evidence pack
python scripts/generate_evidence_pack.py \
    --results results/cv_performance.json \
    --output-dir results/evidence_pack/
```

### Reproducing Manuscript Results

```bash
# Generate all figures and tables from manuscript
python scripts/reproduce_manuscript_results.py \
    --output-dir manuscript_figures/

# Generates:
# - Figure 1: Architecture overview
# - Figure 2: Cross-validated FDP across modes
# - Figure 3: Operating mode trade-offs
# - Figure 4: Feature provenance and firewall
# - Figure 5: Governance evidence pack
# - Supplementary Figure 1: Pareto frontier
# - Table 1: Cross-validated performance summary
```

---

## Operating Modes

### Very-Conservative Mode
**Target:** Minimize false discoveries for high-stakes applications

- **Mean FDP:** 9.06% ± 8.59%
- **Recall:** 0.07
- **Call budget:** ~17 genes per fold (5–12 typical)
- **Dual advantage:** Positive (both branches agree)
- **Best for:**
  - Expensive longitudinal validation studies
  - High-stakes validation scenarios
  - Applications where false discoveries carry substantial costs

### Conservative Mode
**Target:** Balance FDP minimization with moderate recall

- **Mean FDP:** 17.61% ± 7.96%
- **Recall:** 0.10
- **Call budget:** ~23 genes per fold (10–25 typical)
- **Dual advantage:** Negative (ML-driven)
- **Best for:**
  - Exploratory research with moderate FDP tolerance
  - Discovery-phase biomarker screening
  - Multi-target validation campaigns

### Balanced Mode
**Target:** Maximize F1 score for hypothesis generation

- **Mean FDP:** 23.35% ± 6.18%
- **Recall:** 0.12
- **Call budget:** ~29 genes per fold (15–40 typical)
- **Dual advantage:** Negative (ML-driven)
- **Best for:**
  - Hypothesis generation requiring higher recall
  - Pathway enrichment analyses
  - Systems biology investigations

---

## Data Sources

### Aging Gene Databases (Statistical Branch)

- **GenAge Human Aging Genes** (Build 19): 307 manually curated genes
- **GenDR** (version 3): 215 dietary restriction-related genes
- **HAGR longevity genes:** 884 entries across model organisms
- **Aging expression signatures:** 1,259 differentially expressed genes

**Database provenance:** All sources from Human Ageing Genomic Resources (HAGR)

### External Validation Sources

| Source | Count | Description |
|--------|-------|-------------|
| DrugAge | 177 | Lifespan-extending intervention targets |
| CellAge | 250 | Senescence-associated genes (validated markers) |
| GenAge | 307 | Curated aging genes (human subset) |
| LongevityMap | 358 | Significant human longevity associations (GWAS) |
| ITP | 104 | Interventions Testing Program validated targets |
| **Total** | **670** | **Deduplicated external validation set** |

### Orthogonal Biological Features (ML Branch)

**PPI Network Topology** (STRING v11.5)
- Degree centrality
- Betweenness centrality  
- Clustering coefficient
- PageRank score

**Genetic Constraint** (gnomAD v2.1.1)
- Loss-of-function observed/expected upper bound fraction (LOEUF)
- Probability of loss-of-function intolerance (pLI)
- Missense constraint (Z-score)

**Expression Profiles** (GTEx V8) - **DISABLED**
- Breadth (number of tissues with expression)
- Tissue-specificity (tau index)
- Maximum expression level
- **Note:** GTEx features degraded performance and were excluded from final model

**Total features:** 13 orthogonal (89.4%), 3.6% from GWAS Catalog, GTEx disabled

---

## Citation

### Manuscript Citation

```bibtex
@article{jamieson2026dual,
  title={Dual-Validation Biomarker Discovery with Orthogonal Feature Architecture Achieves Sub-25\% False Discovery Rates in Aging Research},
  author={Jamieson, Douglas},
  journal={bioRxiv},
  year={2026},
  note={Preprint}
}
```

### Code Citation (Zenodo)

```bibtex
@software{jamieson2026dual_code,
  author={Jamieson, Douglas},
  title={Dual-Validation Framework - Reference Implementation},
  year={2026},
  publisher={Zenodo},
  doi={10.5281/zenodo.17859441},
  url={https://doi.org/10.5281/zenodo.17859441}
}
```

---

## License

**Research Use Only - Non-Commercial License**

This software is provided for **academic and non-profit research purposes only**.

### Permitted Uses
✅ Academic research and education  
✅ Non-profit organization research  
✅ Modification and redistribution with attribution  
✅ Integration into non-commercial research pipelines  

### Prohibited Uses
❌ Commercial use without explicit written permission  
❌ Clinical decision-making or diagnostic use  
❌ Integration into commercial products or services  
❌ Use in FDA-regulated clinical trials without permission  

### Attribution Requirement
All uses must cite both the manuscript (bioRxiv) and code (Zenodo) as specified above.

See [LICENSE](LICENSE) for complete terms.

---

## Disclaimer

### RESEARCH USE ONLY

**All methods and biomarker candidates reported herein are for research purposes only and are not intended for clinical decision-making.**

- ⚠️ **Not validated for clinical use**
- ⚠️ **Requires prospective clinical validation**
- ⚠️ **Computational ground truth only** (multi-database membership)
- ⚠️ **No FDA approval or regulatory clearance**

The framework has been validated using:
- Cross-validation on computational ground truth (670 validated genes from 5 independent sources)
- Multi-database membership as validation criterion
- Nested optimization to prevent overfitting

**Prospective clinical validation is required before any clinical application.**

---

## Reproducibility

### Reproducibility Guarantees

✅ **Fixed random seed** (42) for all stochastic operations  
✅ **Leakage-safe preprocessing** (fitted on training folds only)  
✅ **Version-controlled dependencies** (requirements.txt)  
✅ **Complete configuration files** (config/)  
✅ **Automated evidence-pack generation** (scripts/)  

### Reproducing Manuscript Results

All results in the manuscript can be reproduced by:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run cross-validation
python scripts/run_cross_validation.py --n-folds 5

# 3. Generate figures and tables
python scripts/reproduce_manuscript_results.py

# 4. Generate evidence pack
python scripts/generate_evidence_pack.py
```

**Expected runtime:** ~30-60 minutes on modern hardware (4+ cores)

---

## Contributing

We welcome contributions that improve reproducibility, performance, or documentation. Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes with clear commit messages
4. Submit a pull request with description of changes

**Focus areas for contributions:**
- Additional validation datasets
- Performance optimizations
- Documentation improvements
- Bug fixes
- Unit tests

---

## Support

### Issues and Questions

- **Bug reports:** Open an issue on GitHub
- **Feature requests:** Open an issue with "enhancement" label
- **Usage questions:** See documentation or open a discussion

### Contact

**Douglas Jamieson, BS, MS, MBA**  
CompAIance LLC, Washington, USA  
Email: compaiancellc@gmail.com  
GitHub: https://github.com/CompAIance

---

## Acknowledgments

The author thanks:
- The scientific community maintaining publicly available aging biomarker databases (GenAge, GenDR, HAGR, CellAge, DrugAge, ITP, LongevityMap)
- The STRING, gnomAD, and GTEx consortia for orthogonal biological feature data
- Reviewers and collaborators who provided feedback on the methodology

---

## Version History

### v1.0.0 (April 2026)
- Initial release corresponding to bioRxiv manuscript #2
- 5-fold cross-validation implementation
- Three operating modes (very-conservative, conservative, balanced)
- Product-of-experts fusion with isotonic calibration
- Automated evidence-pack generation
- Complete reproducibility infrastructure
- Research use license

---

## Technical Notes

### Performance Characteristics

- **Training time:** ~5-10 minutes per fold (5-fold CV = ~30-50 minutes total)
- **Memory usage:** ~2-4 GB peak
- **CPU cores:** Parallelized across available cores (n_jobs=-1)
- **Reproducibility:** Deterministic with fixed random seed

### Feature Firewall Implementation

The feature firewall ensures orthogonality between branches:

- **89.4% orthogonal features:** PPI topology, constraint metrics (never in aging databases)
- **3.6% GWAS Catalog overlap:** Minimal, controlled overlap
- **GTEx disabled:** Expression features degraded dual advantage
- **Provenance tracking:** All feature sources documented

### Governance Infrastructure

The framework includes automated governance artifact generation:

1. **Data Provenance Report:** Complete lineage of all data sources
2. **Model Card:** Standardized ML model documentation
3. **Feature Attribution:** SHAP-based feature importance
4. **Calibration Diagnostics:** Reliability diagrams and ECE metrics
5. **Cross-Validation Audit Trail:** Per-fold performance tracking

---

**Last Updated:** April 11, 2026  
**Manuscript Status:** Submitted to bioRxiv  
**Code Status:** Research prototype - actively maintained  
**DOI:** 10.5281/zenodo.17859441
