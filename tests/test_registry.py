from stationwatch.registry import load_model


def test_registry_load():
    model = load_model("v0003")

    assert model is not None