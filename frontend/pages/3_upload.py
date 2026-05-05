import streamlit as st
from utils.api import upload_file

st.title("📄 Upload Medical Report")

token = st.session_state.get("token")

if not token:
    st.warning("Please login first")
    st.stop()

file = st.file_uploader("Upload PDF/Image", type=["pdf", "png", "jpg", "jpeg"])

if file and st.button("Analyze"):

    with st.spinner("Processing report..."):

        result = upload_file(file, token)

        st.success("Done!")

        st.subheader("📊 Structured Output")

        st.json(result.get("structured_data"))

        st.subheader("📝 Raw OCR Text")

        st.text(result.get("raw_text"))