import streamlit as st
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import pickle
from pathlib import Path
from io import BytesIO

APP_DIR = Path(__file__).resolve().parent

# Load the trained model and class indices
model_path = APP_DIR / "plant_disease_model.h5"
if not model_path.exists():
    st.error(
        "The trained model file is missing. Run all cells in "
        "model_training(Plant_disease_Classifier).ipynb first; "
        "the final cells create plant_disease_model.h5 and class_indices.pkl."
    )
    st.stop()

model = load_model(model_path)

with open(APP_DIR / "class_indices.pkl", 'rb') as f:
    class_indices = pickle.load(f)

# Reverse the class indices dictionary
class_indices = {v: k for k, v in class_indices.items()}

# Function to predict the class of an image
def predict_disease(img_file):
    img = image.load_img(img_file, target_size=(128, 128))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0

    prediction = model.predict(img_array)
    predicted_class = class_indices[np.argmax(prediction)]

    return predicted_class

st.title("Plant Disease Classifier")
st.image(APP_DIR / "img1.jpg", width=710)

st.write("""
Upload an image of a plant leaf, and the model will predict the type of disease.
""")

uploaded_file = st.file_uploader("Choose an image...", type="jpg")

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    st.write("")
    st.write("Classifying...")

    # Predict the disease
    predicted_class = predict_disease(BytesIO(uploaded_file.getvalue()))

    st.write(f"Predicted Disease: {predicted_class}")
