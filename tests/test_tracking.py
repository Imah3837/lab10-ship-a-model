from pathlib import Path


def test_results_file_exists():
    path = Path(
        "reports/results.csv"
    )

    assert path.exists()