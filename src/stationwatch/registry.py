import hashlib
import json
from pathlib import Path

import joblib


def file_hash(path):
    sha = hashlib.sha256()

    with open(path, "rb") as f:
        sha.update(f.read())

    return sha.hexdigest()


def save_model(model, version):
    version_path = Path("registry") / version
    version_path.mkdir(parents=True, exist_ok=True)

    model_path = version_path / "model.joblib"

    joblib.dump(model, model_path)

    metadata = {
        "version": version,
        "sha256": file_hash(model_path),
    }

    with open(version_path / "metadata.json", "w") as f:
        json.dump(metadata, f, indent=4)

    return model_path


def load_model(version):
    version_path = Path("registry") / version

    model_path = version_path / "model.joblib"

    with open(version_path / "metadata.json") as f:
        metadata = json.load(f)

    current_hash = file_hash(model_path)

    if current_hash != metadata["sha256"]:
        raise ValueError(
            "Model file integrity check failed"
        )

    return joblib.load(model_path)