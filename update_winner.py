from stationwatch.card import create_model_card
from stationwatch.registry import save_model
from stationwatch.train import train_model

winner = train_model(
    "logistic",
    logistic_c=0.1,
)

save_model(
    winner,
    "v0003",
)

create_model_card(
    "v0003",
    "Logistic Regression (C=0.1)",
    0.69565,
)

print("Best model saved as v0003")