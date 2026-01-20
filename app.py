import streamlit as st
from inferance import product_and_shelves
import numpy as np
from PIL import Image

st.set_page_config(
    page_title="Shelf & Product Detection",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Shelf & Product Detection ")
uploaded_file = st.file_uploader(
    "📤 Upload Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    img_np = np.array(image)

    with st.spinner("🔍 Processing image..."):
        final_img, count_p, count_s, empty_slots = product_and_shelves(img_np)

    col1, col2 = st.columns([3, 1])

    with col1:
        st.image(final_img, caption="Detection Result", use_column_width=True)

    with col2:
        st.success("📊 Detection Summary")
        st.metric("🛒 Products", count_p)
        st.metric("📚 Shelves", count_s)
        st.metric("📚 Empty_slots", empty_slots)