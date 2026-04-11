# Contributing to Dual-Validation Framework

Thank you for considering contributing to the Dual-Validation Biomarker Discovery Framework! This document provides guidelines for contributions.

---

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Contribution Guidelines](#contribution-guidelines)
- [Testing](#testing)
- [Documentation](#documentation)
- [License](#license)

---

## Code of Conduct

### Our Standards

- Be respectful and inclusive
- Focus on constructive feedback
- Prioritize reproducibility and scientific rigor
- Maintain professional communication

### Scope

This project is for **research purposes only**. All contributions must respect the research-use license and cannot enable prohibited uses (commercial, clinical decision-making).

---

## How to Contribute

### Types of Contributions

We welcome contributions in the following areas:

1. **Bug Fixes**
   - Reproducibility issues
   - Calculation errors
   - Documentation errors

2. **Performance Improvements**
   - Computational efficiency
   - Memory optimization
   - Parallel processing enhancements

3. **Documentation**
   - Usage examples
   - API documentation
   - Tutorial notebooks

4. **Validation Datasets**
   - Additional external validation sources
   - Cross-species validation
   - Domain-specific validation sets

5. **Feature Requests**
   - New operating modes
   - Alternative fusion strategies
   - Additional biological features

---

## Development Setup

### Prerequisites

- Python 3.9+
- Git
- pip

### Setup Steps

```bash
# 1. Fork the repository on GitHub

# 2. Clone your fork
git clone https://github.com/YOUR-USERNAME/dual-validation-framework.git
cd dual-validation-framework

# 3. Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 4. Install dependencies (including dev dependencies)
pip install -r requirements.txt
pip install -r requirements-dev.txt  # If available

# 5. Install pre-commit hooks (if configured)
pre-commit install

# 6. Create a feature branch
git checkout -b feature/your-feature-name
```

---

## Contribution Guidelines

### Before You Start

1. **Search existing issues** to avoid duplication
2. **Open an issue** to discuss major changes before implementing
3. **Review the roadmap** to align with project direction

### Making Changes

1. **Keep changes focused**
   - One feature/fix per pull request
   - Small, reviewable changes preferred

2. **Follow code style**
   - Use `black` for formatting: `black src/`
   - Use `flake8` for linting: `flake8 src/`
   - Follow PEP 8 conventions

3. **Write tests**
   - Add tests for new features
   - Ensure existing tests pass: `pytest tests/`
   - Aim for >80% code coverage

4. **Update documentation**
   - Update README.md if needed
   - Add docstrings (NumPy style)
   - Update CHANGELOG.md

5. **Preserve reproducibility**
   - Maintain fixed random seed (42)
   - Document any stochastic changes
   - Ensure deterministic behavior

### Commit Messages

Follow the Conventional Commits specification:

```
<type>: <description>

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Test additions/modifications
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `chore`: Maintenance tasks

**Examples:**
```
feat: add gamma distribution fusion alternative

Implements gamma distribution fusion as alternative to PoE.
Includes cross-validation comparison with existing methods.

Closes #42
```

```
fix: correct FDP calculation for very-conservative mode

The abstention mechanism was not properly accounting for
conformal coverage guarantees.
```

### Pull Request Process

1. **Update your branch** with latest main
   ```bash
   git checkout main
   git pull upstream main
   git checkout feature/your-feature
   git rebase main
   ```

2. **Run full test suite**
   ```bash
   pytest tests/ -v
   black src/ --check
   flake8 src/
   ```

3. **Push to your fork**
   ```bash
   git push origin feature/your-feature
   ```

4. **Create Pull Request**
   - Use clear title and description
   - Reference related issues
   - Explain motivation and approach
   - Include test results

5. **Code Review**
   - Address reviewer feedback
   - Keep discussion professional
   - Be open to suggestions

6. **Merge**
   - Maintainers will merge after approval
   - Delete feature branch after merge

---

## Testing

### Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_dual_validation.py

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run only fast tests (exclude slow integration tests)
pytest tests/ -m "not slow"
```

### Test Categories

- **Unit tests**: Individual function/method testing
- **Integration tests**: Multi-component testing
- **Validation tests**: Cross-validation reproducibility
- **Performance tests**: Computational efficiency benchmarks

### Writing Tests

```python
import pytest
from src.dual_validation import DualValidationFramework

def test_fdp_calculation():
    """Test FDP calculation is correct."""
    framework = DualValidationFramework(random_seed=42)
    
    # Test setup
    true_positives = 8
    false_positives = 2
    
    # Calculate FDP
    fdp = framework._calculate_fdp(true_positives, false_positives)
    
    # Assert expected result
    assert abs(fdp - 0.2) < 1e-6, "FDP should be 20%"
```

---

## Documentation

### Docstring Format (NumPy Style)

```python
def cross_validate(self, n_folds=5, random_seed=42):
    """
    Perform stratified k-fold cross-validation.
    
    Parameters
    ----------
    n_folds : int, default=5
        Number of cross-validation folds.
    random_seed : int, default=42
        Random seed for reproducibility.
    
    Returns
    -------
    results : dict
        Dictionary containing:
        - mean_fdp : float
            Mean false discovery proportion across folds.
        - std_fdp : float
            Standard deviation of FDP across folds.
        - mean_recall : float
            Mean recall across folds.
        - per_fold_results : list
            Detailed results for each fold.
    
    Examples
    --------
    >>> framework = DualValidationFramework(mode='very_conservative')
    >>> framework.load_data(...)
    >>> results = framework.cross_validate(n_folds=5)
    >>> print(f"Mean FDP: {results['mean_fdp']:.2%}")
    Mean FDP: 9.06%
    """
    pass
```

### Documentation Structure

- **README.md**: Overview, installation, quick start
- **API Documentation**: Auto-generated from docstrings
- **Tutorials**: Jupyter notebooks in `notebooks/`
- **CHANGELOG.md**: Version history and changes

---

## Specific Contribution Areas

### 1. Adding New Validation Sources

If you want to add a new external validation source:

1. Document the source (publication, database, version)
2. Ensure no overlap with existing statistical branch sources
3. Provide curation criteria
4. Update `data/external_validation_labels.csv`
5. Re-run cross-validation to verify results
6. Update README.md data sources section

### 2. Implementing Alternative Fusion Methods

To add a new fusion strategy:

1. Create new file: `src/fusion_methods/<method_name>.py`
2. Implement common interface (inherit from `BaseFusion`)
3. Add cross-validation comparison with PoE
4. Document trade-offs and use cases
5. Add to operating modes configuration

### 3. Performance Optimizations

For performance improvements:

1. Benchmark current implementation
2. Implement optimization
3. Benchmark optimized version
4. Document speed-up and any trade-offs
5. Ensure reproducibility preserved
6. Add performance tests

---

## License Compliance

### Research Use Only

All contributions must comply with the research-use-only license:

- ✅ Contributions for academic/research purposes
- ✅ Improvements to reproducibility
- ✅ Documentation enhancements
- ❌ Features enabling commercial use
- ❌ Features enabling clinical decision-making
- ❌ Integration with commercial products

### Contributor License Agreement

By contributing, you agree that:

1. Your contributions will be licensed under the same research-use license
2. You have the right to submit the contribution
3. Your contributions do not violate any third-party rights

---

## Questions?

- **General questions**: Open a GitHub Discussion
- **Bug reports**: Open a GitHub Issue
- **Security concerns**: Email compaiancellc@gmail.com
- **Commercial licensing**: Email compaiancellc@gmail.com

---

## Recognition

Contributors will be acknowledged in:
- CHANGELOG.md
- GitHub contributors page
- Future manuscript acknowledgments (for substantial contributions)

---

Thank you for contributing to reproducible aging biomarker research! 🧬🔬
