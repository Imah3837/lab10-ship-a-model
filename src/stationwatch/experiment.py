from stationwatch.train import train_model

# Logistic Experiments
train_model("logistic", logistic_c=0.1)
train_model("logistic", logistic_c=1.0)
train_model("logistic", logistic_c=10.0)

# Forest Experiments
train_model("forest", rf_trees=50)
train_model("forest", rf_trees=100)
train_model("forest", rf_trees=200)

print("All experiments completed.")