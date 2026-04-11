# Data Directory

This directory contains the data files required for the dual-validation framework.

---

## Overview

The framework uses three main data files:

1. **gene_universe.csv**: Candidate genes with database features (statistical branch)
2. **external_validation_labels.csv**: Validated genes from independent sources (ground truth)
3. **orthogonal_features.csv**: Biological features independent of aging databases (ML branch)

---

## File Descriptions

### 1. gene_universe.csv

**Purpose:** Candidate gene set with aging database coverage scores

**Structure:**
```csv
gene_symbol,genage_count,gendr_count,hagr_longevity,aging_expression,total_db_score
TP53,1,0,1,1,0.75
APOE,1,1,1,1,1.00
...
```

**Columns:**
- `gene_symbol`: HGNC gene symbol
- `genage_count`: Binary indicator (1 = in GenAge, 0 = not)
- `gendr_count`: Binary indicator (1 = in GenDR, 0 = not)
- `hagr_longevity`: Binary indicator (1 = in HAGR longevity genes, 0 = not)
- `aging_expression`: Binary indicator (1 = differentially expressed in aging, 0 = not)
- `total_db_score`: Normalized database coverage (0-1)

**Size:** 2,437 genes

**Provenance:**
- GenAge Human (Build 19): 307 genes
- GenDR (version 3): 215 genes
- HAGR longevity genes: 884 entries
- Aging expression signatures: 1,259 genes
- **Note:** Genes may appear in multiple sources

---

### 2. external_validation_labels.csv

**Purpose:** Ground truth labels for cross-validation (external to statistical branch)

**Structure:**
```csv
gene_symbol,source,category,validation_year
TP53,CellAge,senescence,2021
APOE,LongevityMap,longevity_gwas,2020
...
```

**Columns:**
- `gene_symbol`: HGNC gene symbol
- `source`: Validation database (DrugAge, CellAge, GenAge, LongevityMap, ITP)
- `category`: Validation category (senescence, longevity, lifespan_extension, curated_aging)
- `validation_year`: Year of validation or database version

**Size:** 670 unique genes

**Source Breakdown:**
| Source | Count | Description |
|--------|-------|-------------|
| DrugAge | 177 | Lifespan-extending intervention targets |
| CellAge | 250 | Senescence-associated genes |
| GenAge | 307 | Curated aging genes (human subset) |
| LongevityMap | 358 | Human longevity GWAS associations |
| ITP | 104 | Interventions Testing Program validated |
| **Total** | **670** | **Deduplicated** |

**Important Notes:**
- Genes may have multiple validation sources
- Deduplication performed by gene symbol
- Minimum validation threshold: Present in ≥1 external source

---

### 3. orthogonal_features.csv

**Purpose:** Biological features independent of aging database membership (ML branch)

**Structure:**
```csv
gene_symbol,degree,betweenness,clustering,loeuf,pli,missense_z,...
TP53,450,0.12,0.35,0.25,0.98,2.5,...
APOE,280,0.08,0.42,0.45,0.75,1.8,...
```

**Feature Categories:**

#### PPI Network Topology (STRING v11.5)
- `degree`: Node degree (number of interaction partners)
- `betweenness`: Betweenness centrality (pathway importance)
- `clustering`: Local clustering coefficient (module density)
- `pagerank`: PageRank score (global network importance)

#### Genetic Constraint (gnomAD v2.1.1)
- `loeuf`: Loss-of-function observed/expected upper bound fraction
- `pli`: Probability of loss-of-function intolerance
- `missense_z`: Missense constraint Z-score

#### Expression Profiles (GTEx V8) - **CURRENTLY DISABLED**
- `expression_breadth`: Number of tissues with detectable expression
- `tissue_specificity_tau`: Tau index (tissue-specificity score)
- `max_expression`: Maximum expression level across tissues

**Note:** GTEx features degraded dual advantage and are excluded from final model

**Feature Count:**
- Total features: 13 implemented
- Orthogonal (never in aging databases): 89.4%
- GWAS Catalog overlap: 3.6%
- GTEx features: Disabled in production model

**Provenance:**
- STRING: https://string-db.org/ (v11.5, downloaded 2024)
- gnomAD: https://gnomad.broadinstitute.org/ (v2.1.1)
- GTEx: https://gtexportal.org/ (V8)

---

## Data Acquisition

### Downloading Source Data

The original data sources are publicly available:

1. **GenAge Human**
   - URL: https://genomics.senescence.info/genes/
   - File: genage_human.csv (Build 19)

2. **GenDR**
   - URL: https://genomics.senescence.info/diet/
   - File: gendr_genes.csv (version 3)

3. **HAGR Longevity Genes**
   - URL: https://genomics.senescence.info/longevity/
   - File: longevity_genes.csv

4. **DrugAge**
   - URL: https://genomics.senescence.info/drugs/
   - File: drugage.csv

5. **CellAge**
   - URL: http://genomics.senescence.info/cells/
   - File: cellage_senescence.csv

6. **LongevityMap**
   - URL: https://genomics.senescence.info/longevity/
   - File: longevitymap_associations.csv

7. **ITP**
   - URL: https://www.nia.nih.gov/research/dab/interventions-testing-program-itp
   - File: itp_compounds.csv

8. **STRING**
   - URL: https://string-db.org/cgi/download
   - File: 9606.protein.links.v11.5.txt.gz

9. **gnomAD**
   - URL: https://gnomad.broadinstitute.org/downloads
   - File: gnomad.v2.1.1.lof_metrics.by_gene.txt.gz

10. **GTEx**
    - URL: https://gtexportal.org/home/datasets
    - File: GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_median_tpm.gct.gz

---

## Data Processing Pipeline

### 1. Gene Universe Construction

```python
# Merge aging databases
gene_universe = merge_aging_databases(
    genage='data/raw/genage_human.csv',
    gendr='data/raw/gendr_genes.csv',
    hagr_longevity='data/raw/longevity_genes.csv',
    aging_expression='data/raw/aging_expression_genes.csv'
)

# Calculate database coverage scores
gene_universe['total_db_score'] = normalize_coverage(gene_universe)

# Save
gene_universe.to_csv('data/gene_universe.csv', index=False)
```

### 2. External Validation Labels

```python
# Merge external validation sources
validation_labels = merge_validation_sources(
    drugage='data/raw/drugage.csv',
    cellage='data/raw/cellage_senescence.csv',
    genage='data/raw/genage_human.csv',
    longevitymap='data/raw/longevitymap_associations.csv',
    itp='data/raw/itp_compounds.csv'
)

# Deduplicate and filter
validation_labels = validation_labels.drop_duplicates(subset='gene_symbol')
validation_labels = validation_labels[validation_labels['gene_symbol'].isin(gene_universe['gene_symbol'])]

# Save
validation_labels.to_csv('data/external_validation_labels.csv', index=False)
```

### 3. Orthogonal Features

```python
# Extract PPI features from STRING
ppi_features = extract_ppi_features('data/raw/9606.protein.links.v11.5.txt.gz')

# Extract constraint features from gnomAD
constraint_features = extract_constraint_features('data/raw/gnomad.v2.1.1.lof_metrics.by_gene.txt.gz')

# Extract expression features from GTEx (DISABLED)
# expression_features = extract_expression_features('data/raw/GTEx_Analysis_v8_gene_median_tpm.gct.gz')

# Merge
orthogonal_features = merge_features(ppi_features, constraint_features)

# Filter to gene universe
orthogonal_features = orthogonal_features[orthogonal_features['gene_symbol'].isin(gene_universe['gene_symbol'])]

# Save
orthogonal_features.to_csv('data/orthogonal_features.csv', index=False)
```

---

## Data Quality Checks

### Validation Checks

1. **Gene symbol consistency**
   - All genes use HGNC official symbols
   - No deprecated symbols
   - No duplicates within files

2. **Feature completeness**
   - Missing values: <5% per feature
   - Imputation: Median imputation for <5% missing
   - Exclusion: Features with >5% missing

3. **Feature orthogonality**
   - PPI/constraint features: 89.4% orthogonal to aging databases
   - GWAS overlap: 3.6% (controlled)
   - GTEx: Disabled due to dual advantage degradation

4. **External validation independence**
   - No overlap between validation sources and statistical branch
   - GenAge appears in both but is excluded from statistical branch when used for validation

---

## Data Updates

### Version History

**v1.0 (April 2026)**
- Initial data release
- GenAge Build 19
- GenDR version 3
- STRING v11.5
- gnomAD v2.1.1
- GTEx V8 (features disabled)

### Update Procedure

To update data sources:

1. Download new versions of source databases
2. Run data processing pipeline scripts
3. Verify data quality checks pass
4. Re-run cross-validation to ensure results are reproducible
5. Document changes in CHANGELOG.md
6. Update version numbers in data files

---

## Data Availability Statement

All source data are publicly available from their respective databases. The processed data files in this repository are derived works that combine multiple public sources and are provided under the research-use-only license.

**Citation Requirements:**

When using these data, please cite:
1. The dual-validation manuscript (bioRxiv)
2. The original data sources (GenAge, STRING, gnomAD, etc.)

---

## Contact

For questions about data:
- **Data processing issues**: Open GitHub issue
- **Data source questions**: Contact original database maintainers
- **License questions**: compaiancellc@gmail.com

---

**Last Updated:** April 11, 2026
