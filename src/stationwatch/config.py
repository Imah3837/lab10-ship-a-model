from dataclasses import dataclass
import os
import yaml


@dataclass(frozen=True)
class Config:
    seed: int
    model_type: str
    warning_threshold: float

    logistic_c: float = 1.0
    rf_trees: int = 100

    runs_dir: str = "runs"
    registry_dir: str = "registry"


def load_config(path="configs/base.yaml"):
    with open(path, "r") as f:
        data = yaml.safe_load(f)

    if "STATIONWATCH_SEED" in os.environ:
        data["seed"] = int(os.environ["STATIONWATCH_SEED"])

    if "STATIONWATCH_MODEL_TYPE" in os.environ:
        data["model_type"] = os.environ["STATIONWATCH_MODEL_TYPE"]

    if "STATIONWATCH_WARNING_THRESHOLD" in os.environ:
        data["warning_threshold"] = float(
            os.environ["STATIONWATCH_WARNING_THRESHOLD"]
        )

    return Config(**data)