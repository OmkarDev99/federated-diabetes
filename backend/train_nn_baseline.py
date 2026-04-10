import pandas as pd
import tensorflow as tf
from sklearn.model_selection import train_test_split

print("TensorFlow Version:", tf.__version__)
print("Num GPUs Available:", len(tf.config.list_physical_devices('GPU')))

# Load dataset
df = pd.read_csv("../dataset/cleaned_diabetic_data.csv")

# Separate target
y = df["diabetic"].map({"Yes": 1, "No": 0})
X = df.drop(columns=["ID", "diabetic", "Risk"], errors="ignore")

# One-hot encoding (without exploding memory)
X = pd.get_dummies(X)

# Convert to float32 to reduce memory
X = X.astype("float32")

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X.values, y.values, test_size=0.2, random_state=42
)

# Smaller neural network (memory friendly)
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

print("Training started...\n")

model.fit(X_train, y_train, epochs=3, batch_size=512)

loss, accuracy = model.evaluate(X_test, y_test)

print("\nNeural Network Accuracy:", accuracy)