# stationwatch: will this station run out of bikes?

## What it does

StationWatch predicts whether a bike-share station is likely to run out of bikes. The application uses machine learning models trained on synthetic station-hour data generated from bike_data.py.

## How to run it

Install dependencies:

```bash
pip install -r requirements.txt
pip install -e .
```

Run the application:

```bash
python -m stationwatch.serve
```

## Configuration

Configuration is managed using YAML files in the configs directory.

Available configurations:

- base.yaml
- forest.yaml

Environment variables may also be used to override settings.

## Data and split

Data is generated using bike_data.py.

Features:

- hour
- weekday
- temp_c
- rain_mm
- capacity
- bikes_now
- event_nearby
- minutes_since_restock

The dataset is split into:

- Training: 60%
- Validation: 20%
- Test: 20%

A SHA256 fingerprint is generated to ensure reproducibility.

## Experiments

Six experiments were executed.

Logistic Regression:

- C=0.1 → F1 = 0.69565
- C=1.0 → F1 = 0.69449
- C=10.0 → F1 = 0.69012

Random Forest:

- 50 trees → F1 = 0.65749
- 100 trees → F1 = 0.65299
- 200 trees → F1 = 0.65866

Best model:

- Logistic Regression
- C=0.1
- Validation F1 = 0.69565

## Versions

Registry versions:

- v0001 – Initial Logistic Regression
- v0002 – Random Forest
- v0003 – Production Model (Best Performer)

Each version includes:

- model.joblib
- metadata.json
- MODEL_CARD.md

## Running the app

Start:

```bash
python -m stationwatch.serve
```

The Gradio interface provides probability predictions and validates user input.

## Tests

Run:

```bash
pytest
```

Current status:

- 6 tests passed

## Limitations

The dataset is synthetic and may not reflect real-world bike-share usage patterns.

Further tuning and real-world data would improve model performance.