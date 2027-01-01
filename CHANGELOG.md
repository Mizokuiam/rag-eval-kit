# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Placeholder for future changes.

### Changed
-

### Fixed
- Faithfulness and relevancy now require a single verdict. Ambiguous judge responses return None.

## [0.1.0] - 2024-03-28

### Added
- Initial project structure and core evaluation logic (`rag_eval_kit/core.py`).
- Core metrics: Context Precision, Context Recall, Faithfulness (LLM-based), Answer Relevancy (LLM-based).
- Example usage script (`evaluate.py`) with dummy components.
- Sample dataset (`sample_dataset.jsonl`).
- Basic requirements (`requirements.txt`).
- Professional GitHub documentation: README, LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT.
- GitHub templates: Issue templates (Bug, Feature), Pull Request template.
- Basic GitHub Actions CI workflow (`python-ci.yml`) for linting and basic check.
- CHANGELOG file.
- `.gitignore` file.
- Development requirements (`requirements-dev.txt`).