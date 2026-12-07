import pandas as pd
import gradio as gr

from stationwatch.registry import load_model

model = load_model("v0003")


def predict(
    hour,
    weekday,
    temp_c,
    rain_mm,
    capacity,
    bikes_now,
    event_nearby,
    minutes_since_restock,
):
    # Validation
    if hour < 5 or hour > 22:
        return "Hour must be between 5 and 22"

    if weekday < 0 or weekday > 6:
        return "Weekday must be between 0 and 6"

    if capacity <= 0:
        return "Capacity must be greater than 0"

    X = pd.DataFrame(
        [
            {
                "hour": hour,
                "weekday": weekday,
                "temp_c": temp_c,
                "rain_mm": rain_mm,
                "capacity": capacity,
                "bikes_now": bikes_now,
                "event_nearby": event_nearby,
                "minutes_since_restock": minutes_since_restock,
            }
        ]
    )

    probability = model.predict_proba(X)[0][1]

    return f"Probability station runs empty: {probability:.2%}"


app = gr.Interface(
    fn=predict,
    inputs=[
        gr.Number(label="hour"),
        gr.Number(label="weekday"),
        gr.Number(label="temp_c"),
        gr.Number(label="rain_mm"),
        gr.Number(label="capacity"),
        gr.Number(label="bikes_now"),
        gr.Number(label="event_nearby"),
        gr.Number(label="minutes_since_restock"),
    ],
    outputs="text",
    title="StationWatch: Bike Shortage Predictor",
    description="Predict the probability that a bike-share station will run out of bikes.",
)


if __name__ == "__main__":
    app.launch()