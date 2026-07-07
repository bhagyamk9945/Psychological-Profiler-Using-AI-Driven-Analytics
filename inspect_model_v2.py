import tensorflow as tf
import os
with open("model_shape.txt", "w") as f:
    try:
        model = tf.keras.models.load_model("e:/MCA NOTES/AI PROJECT - Copy/models/image_model.h5")
        f.write(f"Shape: {model.input_shape}")
    except Exception as e:
        f.write(f"Error: {e}")
