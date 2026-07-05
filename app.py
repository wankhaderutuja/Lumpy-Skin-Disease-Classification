import streamlit as st 
from PIL import Image
from utils import load_model, predict
import os

st.set_page_config(
    page_title="Lumpy Skin Disease Detector (DenseNet121)",
    layout="centered"
)

col1, col2 = st.columns([1, 4])

with col1:
    if os.path.exists("assets/logo.png"):
        st.image("assets/logo.png", width=90)
    else:
        st.write("")  

with col2:
    st.title("Lumpy Skin Disease Detector")
    st.subheader("Using DenseNet121 Deep Learning Model")

st.markdown(
    """
    <p style='text-align: justify;'>
    This web app helps detect <b>Lumpy Skin Disease (LSD)</b> in cattle using a deep learning model trained on cow skin images.
    Upload an image to predict whether the cow is <b>Healthy</b> or <b>LSD-affected</b>.
    </p>
    """,
    unsafe_allow_html=True
)

@st.cache_resource
def get_model():
    return load_model(r"model/lsd_densenet121_model.pth")

model = get_model()

with st.expander("ℹ️ Model Information"):
    st.markdown(
        """
        - **Model Used:** DenseNet121  
        - **Framework:** PyTorch  
        - **Trained On:** Lumpy Skin Disease (LSD) cow image dataset  
        - **Classes:** Healthy, LSD-affected  
        """
    )

st.markdown("### 📤 Upload Image for Prediction")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_container_width=True)
    
    if st.button("🔍 Predict"):
        with st.spinner("Analyzing image..."):
            label, confidence = predict(model, image)
            st.success(f" Prediction: **{label}**")
            st.info(f" Confidence: {confidence*100:.2f}%")
            st.progress(confidence)

st.markdown("---")
st.markdown("###  Try Sample Images")

sample_col1, sample_col2 = st.columns(2)
with sample_col1:
    if os.path.exists("assets/sample_healthy.jpg"):
        st.image("assets/sample_healthy.jpg", caption="Healthy Cow", use_container_width=True)
with sample_col2:
    if os.path.exists("assets/sample_lsd.jpg"):
        st.image("assets/sample_lsd.jpg", caption="LSD-Affected Cow", use_container_width=True)

st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>"
    "Developed by <b>Team AgroVision</b> | © 2025</p>",
    unsafe_allow_html=True
)
