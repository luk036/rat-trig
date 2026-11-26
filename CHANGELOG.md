# Changelog

## Unreleased

### Maintenance
- **Packaging**: declared `python_requires >= 3.11`, expanded PyPI classifiers
  and project URLs, and removed the PyScaffold `setup.py`/`requirements/`
  leftovers. Add PyPI and Python-version badges to the README.
- **CI**: added lint (pre-commit) and coverage/doctest jobs, dropped the no-op
  `finalize` and duplicate tag-publish jobs, and added Python 3.13 to the test
  matrix.
- **Type checking**: `mypy` now checks the tests as well and excludes build
  artifacts; `fail_under = 95` is enforced by coverage.
- **Documentation**: replaced the PyScaffold boilerplate on the Sphinx landing
  page and corrected the README (Codecov badge, exact int/Fraction inputs).
- **Repository hygiene**: removed stale skeleton coverage exclusions, pytest
  cache warnings, and local experiment caches.

## Version 0.5 (2026-11-20)

### Maintenance
- **Package metadata**: Replaced the PyScaffold placeholder fields in `setup.cfg`. (#97ca2ca)

## Version 0.4 (2026-10-09)

### Bug Fixes
- **mypy config**: Removed the duplicate `ignore_missing_imports` entry from `mypy.ini`. (#a50da4a)

### Code Cleanup
- **Removed dead `skeleton.py`**: Deleted the leftover PyScaffold `skeleton.py` (158 lines). (#74e1ead)

## Version 0.3 (2026-07-16)

### Testing & Code Quality
- **Coverage raised 53%→100%**: Excluded skeleton.py from coverage and added pragma for remaining uncovered lines. (#e2858f5)

### Code Cleanup
- **Removed PyScaffold boilerplate**: Deleted `skeleton.py` and `test_skeleton.py`, removed Python < 3.9 compat, dead entry points, stale `IFLOW.md`, duplicate `LICENSE`. (#68137c8)

### Build & CI
- **CI repair**: Fixed broken entry_points and remaining skeleton imports. (#4074c69)

## Version 0.2 (Upcoming)

- Improve documentation and examples
- Add comprehensive README with installation and usage instructions
- Fix import warnings in package initialization
- Add GitHub Actions CI/CD pipeline

## Version 0.1 (2024)

### Initial Release

- Core rational trigonometry functions implemented:
  - `quad()` - Quadrance calculation
  - `dot()` - Dot product
  - `cross()` - Cross product
  - `spread()` - Spread calculation
  - `archimedes()` - Archimedes' formula
  - `spread_law()` - Law of spreads
  - `triple_quad_formula()` - Triple quad formula

### Features

- Support for multiple numeric types: `int`, `float`, `Fraction`
- Comprehensive type hints throughout
- 99% test coverage with 36 unit tests
- Property-based testing with Hypothesis
- Documentation with Sphinx and MyST parser
- SVG diagrams in docstrings using svgbob

### Testing

- All core functions thoroughly tested
- Edge cases covered (zero vectors, degenerate triangles, etc.)
- Property-based tests for mathematical invariants
- Vector operation properties verified (commutativity, distributivity, etc.)

### Development Tools

- Code formatting with Black (120 character line length)
- Import sorting with isort
- Linting with flake8
- Type checking with mypy (Python 3.12)
- Pre-commit hooks configured
- Tox for testing automation
