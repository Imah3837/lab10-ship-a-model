from stationwatch.data import get_data_splits


def test_data_split_sizes():
    (
        X_train,
        X_val,
        X_test,
        y_train,
        y_val,
        y_test,
        fingerprint,
    ) = get_data_splits()

    assert len(X_train) > len(X_val)
    assert len(X_train) > len(X_test)