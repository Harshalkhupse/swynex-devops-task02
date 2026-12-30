import json
import sys
from pathlib import Path

REQUIRED_FIELDS = {"run_id", "stage", "status", "duration_seconds", "version"}
ALLOWED_STAGES = {"received", "processing", "shipped", "complete"}
ALLOWED_STATUSES = {"pending", "open", "closed"}


def validate_records(file_path: str) -> list[str]:
    path = Path(file_path)
    if not path.exists():
        return [f"ERROR: Input file missing: {file_path}"]

    content = path.read_text(encoding="utf-8").strip()
    if not content:
        return [f"ERROR: Input file is empty: {file_path}"]

    try:
        data = json.loads(content)
    except json.JSONDecodeError as exc:
        return [f"ERROR: Invalid JSON format: {exc}"]

    if not isinstance(data, list) or len(data) == 0:
        return ["ERROR: Input must be a non-empty JSON list"]

    errors = []
    for idx, record in enumerate(data, start=1):
        missing = REQUIRED_FIELDS - set(record.keys())
        if missing:
            errors.append(f"Record {idx}: Missing fields {sorted(missing)}")
            continue

        if not str(record["run_id"]).startswith("RUN-"):
            errors.append(f"Record {idx}: Invalid run_id '{record['run_id']}'")

        if record["stage"] not in ALLOWED_STAGES:
            errors.append(f"Record {idx}: Invalid stage '{record['stage']}'")

        if record["status"] not in ALLOWED_STATUSES:
            errors.append(f"Record {idx}: Invalid status '{record['status']}'")

        duration = record["duration_seconds"]
        if not isinstance(duration, (int, float)) or duration <= 0:
            errors.append(
                f"Record {idx}: duration_seconds must be > 0, got '{duration}'"
            )

        if not str(record["version"]).strip():
            errors.append(f"Record {idx}: version cannot be empty")

    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 src/validate_data.py <path-to-json>")
        sys.exit(2)

    validation_errors = validate_records(sys.argv[1])
    if validation_errors:
        print("VALIDATION FAILED:")
        for err in validation_errors:
            print(f" - {err}")
        sys.exit(1)

    print(f"VALIDATION PASSED: {sys.argv[1]}")
    sys.exit(0)
