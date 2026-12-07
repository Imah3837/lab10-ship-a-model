from pathlib import Path


def test_model_card_exists():
    path = Path(
        "registry/v0003/MODEL_CARD.md"
    )

    assert path.exists()