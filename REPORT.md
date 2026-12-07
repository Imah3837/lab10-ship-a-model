# StationWatch Final Report

## Overview

StationWatch was developed to predict whether a bike-share station will run out of bikes during the following hour. The project follows a complete machine learning lifecycle including configuration management, reproducible data splitting, experiment tracking, model registry versioning, integrity validation, automated testing, and deployment through a Gradio application.

## Metric Selection

F1 score was selected as the primary evaluation metric because the dataset contains an imbalance between positive and negative outcomes. F1 score balances precision and recall and is more informative than accuracy for this prediction task.

## Baseline Performance

A DummyClassifier using the most frequent class was used as the baseline model. The baseline F1 score was 0.0, establishing the minimum acceptable performance level.

## Experiment Results

Six experiments were conducted.

Logistic Regression:
- C=0.1 → F1 = 0.69565
- C=1.0 → F1 = 0.69449
- C=10.0 → F1 = 0.69012

Random Forest:
- 50 trees → F1 = 0.65749
- 100 trees → F1 = 0.65299
- 200 trees → F1 = 0.65866

The best-performing model was Logistic Regression with C=0.1, achieving a validation F1 score of 0.69565.

## Model Registry

The selected production model was promoted to registry version v0003. Each model version includes a serialized model file, metadata containing SHA256 integrity information, and a MODEL_CARD.md file documenting intended use, results, and limitations.

## Reproducibility

The project uses deterministic random seeds, configuration files, environment overrides, and SHA256 data fingerprints to ensure reproducible experiments and model training.

## Deployment

A Gradio application was implemented to provide probability predictions through a user-friendly interface. Input validation prevents invalid values and returns helpful error messages.

## Limitations

The primary limitation is that all training data is synthetic. Results may not generalize to real bike-share systems without retraining on operational station data.

## Conclusion

The final production model is Logistic Regression (C=0.1) with a validation F1 score of 0.69565. The project successfully implemented experiment tracking, model versioning, integrity validation, automated testing, and deployment, satisfying the requirements of the assignment.