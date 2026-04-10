import flwr as fl
import pandas as pd
import tensorflow as tf

import sys
# 🔴 CHANGE THIS FOR EACH HOSPITAL
DATA_PATH = sys.argv[1] if len(sys.argv) > 1 else "../dataset/hospital1.csv"
TEST_PATH = DATA_PATH.replace(".csv", "_test.csv")
# hospital1.csv
# hospital2.csv
# hospital3.csv


# Load training and testing datasets explicitly
df_train = pd.read_csv(DATA_PATH)
df_test = pd.read_csv(TEST_PATH)

# Separate target for training
y_train = df_train["diabetic"].map({"Yes": 1, "No": 0})
X_train = df_train.drop(columns=["ID", "diabetic"])

# Separate target for testing
y_test = df_test["diabetic"].map({"Yes": 1, "No": 0})
X_test = df_test.drop(columns=["ID", "diabetic"])

# ------------------------------
# 🔥 One-hot encoding
X_train = pd.get_dummies(X_train)
X_test = pd.get_dummies(X_test)

# Load global feature template
feature_cols = pd.read_csv("feature_columns.csv", header=None)[0].tolist()

# Add missing columns safely and quickly
X_train = X_train.reindex(columns=feature_cols, fill_value=0)
X_test = X_test.reindex(columns=feature_cols, fill_value=0)

# Convert to float32 (memory efficient)
X_train = X_train.astype("float32").values
X_test = X_test.astype("float32").values
y_train = y_train.values
y_test = y_test.values
# ------------------------------

# Build neural network
def create_model():
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(32, activation='relu'),
        tf.keras.layers.Dense(1, activation='sigmoid')
    ])

    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    return model


model = create_model()


# Flower Client Class
class FlowerClient(fl.client.NumPyClient):

    def get_parameters(self, config):
        return model.get_weights()

    def fit(self, parameters, config):
        model.set_weights(parameters)
        model.fit(X_train, y_train, epochs=1, batch_size=512, verbose=0)
        return model.get_weights(), len(X_train), {}

    def evaluate(self, parameters, config):
        model.set_weights(parameters)
        loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
        return loss, len(X_test), {"accuracy": accuracy}


# Start client
if __name__ == "__main__":
    fl.client.start_numpy_client(
        server_address="localhost:8080",
        client=FlowerClient(),
    )