from src.validate_data import validate_records


def test_normal_case_passes():
    errors = validate_records("data/mock-input.json")
    assert errors == [], f"Expected no errors, got: {errors}"


def test_empty_input_fails():
    errors = validate_records("data/synthetic-empty.json")
    assert len(errors) > 0
    assert "non-empty JSON list" in errors[0]


def test_missing_file_fails():
    errors = validate_records("data/does-not-exist.json")
    assert len(errors) > 0
    assert "Input file missing" in errors[0]


def test_constraint_violation_fails():
    errors = validate_records("data/synthetic-invalid.json")
    assert any("Invalid stage" in e for e in errors)
    assert any("duration_seconds must be > 0" in e for e in errors)
