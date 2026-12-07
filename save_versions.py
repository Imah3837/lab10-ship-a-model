from stationwatch.card import create_model_card
from stationwatch.registry import save_model
from stationwatch.train import train_model

model1 = train_model("logistic")
save_model(model1, "v0001")

create_model_card(
    "v0001",
    "Logistic Regression",
    0.6945,
)

model2 = train_model("forest")
save_model(model2, "v0002")

create_model_card(
    "v0002",
    "Random Forest",
    0.6530,
)

print("Registry complete")