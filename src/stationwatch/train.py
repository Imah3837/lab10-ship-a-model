from pathlib import Path

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score

from stationwatch.data import get_data_splits
from stationwatch.tracking import log_run


def train_model(
    model_type="logistic",
    seed=42,
    logistic_c=1.0,
    rf_trees=100,
):
    (
        X_train,
        X_val,
        X_test,
        y_train,
        y_val,
        y_test,
        fingerprint,
    ) = get_data_splits(seed)

    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)

    baseline_preds = baseline.predict(X_val)
    baseline_f1 = f1_score(y_val, baseline_preds)

    if model_type == "forest":
        model = RandomForestClassifier(
            n_estimators=rf_trees,
            random_state=seed,
        )
    else:
        model = LogisticRegression(
            C=logistic_c,
            max_iter=1000,
            random_state=seed,
        )

    model.fit(X_train, y_train)

    predictions = model.predict(X_val)
    validation_f1 = f1_score(y_val, predictions)

    run_data = {
        "seed": seed,
        "model_type": model_type,
        "logistic_c": logistic_c,
        "rf_trees": rf_trees,
        "baseline_f1": baseline_f1,
        "validation_f1": validation_f1,
        "fingerprint": fingerprint,
    }

    log_run(run_data)

    Path("reports").mkdir(exist_ok=True)

    results_file = Path("reports/results.csv")

    pd.DataFrame([run_data]).to_csv(
        results_file,
        mode="a",
        index=False,
        header=not results_file.exists(),
    )

    return model