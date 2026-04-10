import tensorflow as tf
import os

def convert():
    h5_path = "federated_global_model.h5"
    tflite_path = "model.tflite"
    
    if not os.path.exists(h5_path):
        print(f"Error: {h5_path} not found.")
        return

    print(f"Loading {h5_path}...")
    model = tf.keras.models.load_model(h5_path)
    
    print("Converting to TFLite...")
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    tflite_model = converter.convert()
    
    print(f"Saving to {tflite_path}...")
    with open(tflite_path, "wb") as f:
        f.write(tflite_model)
        
    print(f"Success! {tflite_path} created. Size: {os.path.getsize(tflite_path) / 1024:.2f} KB")

if __name__ == "__main__":
    convert()
