import hashlib

import pandas as pd
from sklearn.model_selection import train_test_split

from bike_data import FEATURES, TARGET, make_station_hours


def get_data_splits(seed=42):
    df = make_station_hours(seed=seed)

    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_temp, y_train, y_temp = train_test_split(
        X,
        y,
        test_size=0.4,
        random_state=seed,
        stratify=y,
    )

    X_val, X_test, y_val, y_test = train_test_split(
        X_temp,
        y_temp,
        test_size=0.5,
        random_state=seed,
        stratify=y_temp,
    )

    fingerprint = hashlib.sha256(
        pd.util.hash_pandas_object(X_train).values
    ).hexdigest()

    return (
        X_train,
        X_val,
        X_test,
        y_train,
        y_val,
        y_test,
        fingerprint,
    )