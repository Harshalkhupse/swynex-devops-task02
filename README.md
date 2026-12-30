# Swynex DevOps Internship – Task 02: Build CI Tests

## Overview
Automated CI **lint** (`flake8`) and **test** (`pytest`) gates using GitHub Actions to validate simulated pipeline run records.

## Files & Workflow
- **Supplied input:** `data/practice-data.csv`, `data/data-dictionary.csv`, `data/mock-input.json` (24 synthetic records)
- **Synthetic test inputs:** `data/synthetic-empty.json`, `data/synthetic-invalid.json`
- **Validation script:** `src/validate_data.py`
- **Tests:** `tests/test_ci.py`
- **CI Config:** `.github/workflows/ci.yml`
- **Evidence:** `evidence/` (`lint-log.txt`, `pytest-log.txt`, `run-*.txt`, `validation-template.csv`)

## Assumptions & Limitations
- All data is **synthetic** (no credentials, secrets, or real records).
- Fields: `run_id`, `stage`, `status`, `duration_seconds` (> 0), `version`. Missing values fail explicitly instead of silent replacement.
- Validates JSON input directly; CSV conversion is out of scope.
