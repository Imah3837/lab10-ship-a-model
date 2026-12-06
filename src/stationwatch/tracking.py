import json
from pathlib import Path


def log_run(run_data):
    runs_dir = Path("runs")
    runs_dir.mkdir(exist_ok=True)

    log_file = runs_dir / "runs.jsonl"

    with open(log_file, "a") as f:
        f.write(json.dumps(run_data) + "\n")