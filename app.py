import streamlit as st
import numpy as np
import cv2
from tensorflow import keras
from PIL import Image

# page config
st.set_page_config(page_title="Digit Recognizer", page_icon="✍️", layout="centered")

# custom CSS styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fb;
    }
    .title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        color: #2c3e50;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        color: #7f8c8d;
        margin-bottom: 30px;
    }
    .card {
        background: white;
        padding: 25px;
        border-radius: 18px;
        box-shadow: 0px 8px 25px rgba(0,0,0,0.08);
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# load model
model = keras.models.load_model("digit_model.h5")

# title section
st.markdown('<div class="title">✍️ Handwritten Digit Recognition</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Upload an image and let AI predict the number</div>', unsafe_allow_html=True)

# upload box
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload a digit image", type=["png","jpg","jpeg"])
    st.markdown('</div>', unsafe_allow_html=True)

# prediction section
if uploaded_file is not None:
    image = Image.open(uploaded_file).convert('RGB')
    st.image(image, caption="Uploaded Image", width=200)

    img = np.array(image)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (28,28))

    # match MNIST format
    resized = 255 - resized
    resized = resized / 255.0
    reshaped = resized.reshape(1,28,28)

    prediction = model.predict(reshaped)
    digit = np.argmax(prediction)
    confidence = np.max(prediction)*100

    st.markdown(f"""
        <div class="card">
            <h2 style="text-align:center;color:#27ae60;">Predicted Digit: {digit}</h2>
            <p style="text-align:center;color:#555;">Confidence: {confidence:.2f}%</p>
        </div>
    """, unsafe_allow_html=True)