import flwr as fl
import tensorflow as tf
import pandas as pd


# Create model
def create_model(input_dim):
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(64, activation='relu', input_shape=(input_dim,)),
        tf.keras.layers.Dense(32, activation='relu'),
        tf.keras.layers.Dense(1, activation='sigmoid')
    ])

    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    return model


# Custom Strategy to Save Model
class SaveModelStrategy(fl.server.strategy.FedAvg):

    def __init__(self, input_dim, **kwargs):
        super().__init__(**kwargs)
        self.input_dim = input_dim

    def aggregate_fit(self, server_round, results, failures):

        # Call original aggregation
        aggregated_result = super().aggregate_fit(server_round, results, failures)

        if aggregated_result is not None:
            parameters_aggregated, _ = aggregated_result  # 🔥 unpack tuple

            if parameters_aggregated is not None:
                # Convert parameters to numpy arrays
                ndarrays = fl.common.parameters_to_ndarrays(parameters_aggregated)

                # Rebuild model and set weights
                model = create_model(self.input_dim)
                model.set_weights(ndarrays)

                # Save model
                model.save("federated_global_model.h5")
                print(f"\n💾 Global model saved after round {server_round}\n")

        return aggregated_result


def main():
    print("🚀 Starting Federated Learning Server...\n")

    # Load feature template
    feature_cols = pd.read_csv("feature_columns.csv", header=None)[0].tolist()
    input_dim = len(feature_cols)

    import glob
    existing_hospitals = glob.glob("../dataset/hospital[0-9]*.csv")
    existing_hospitals = [h for h in existing_hospitals if "_test.csv" not in h]
    num_clients = len(existing_hospitals)
    if num_clients == 0:
        num_clients = 3

    print(f"📊 Detected {num_clients} dataset files. Server expects {num_clients} clients to connect.")

    strategy = SaveModelStrategy(
        input_dim=input_dim,
        fraction_fit=1.0,
        fraction_evaluate=1.0,
        min_fit_clients=num_clients,
        min_evaluate_clients=num_clients,
        min_available_clients=num_clients,
    )

    fl.server.start_server(
        server_address="localhost:8080",
        config=fl.server.ServerConfig(num_rounds=5),
        strategy=strategy,
    )


if __name__ == "__main__":
    main()