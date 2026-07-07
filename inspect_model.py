import tensorflow as tf
try:
    model = tf.keras.models.load_model("e:/MCA NOTES/AI PROJECT - Copy/models/image_model.h5")
    print(f"Model Input Shape: {model.input_shape}")
except Exception as e:
    print(f"Error: {e}")
