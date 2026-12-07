from stationwatch.serve import predict


def test_invalid_hour():
    result = predict(
        25,
        1,
        20,
        0,
        23,
        2,
        1,
        300,
    )

    assert result == "Hour must be between 5 and 22"