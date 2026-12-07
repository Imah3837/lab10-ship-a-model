from stationwatch.config import Config


def test_config_creation():
    config = Config(
        seed=42,
        model_type="logistic",
        warning_threshold=0.5,
    )

    assert config.seed == 42