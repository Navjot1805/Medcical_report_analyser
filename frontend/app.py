import streamlit as st

st.set_page_config(page_title="Medical Report Analyzer", layout="centered")

st.title("🩺 Medical Report Analyzer")

st.write("Use sidebar to navigate")

page = st.sidebar.selectbox("Menu", ["Login", "Profile", "Upload Report"])

if page == "Login":
    st.switch_page("pages/login.py")

elif page == "Profile":
    st.switch_page("pages/2_profile.py")

elif page == "Upload Report":
    st.switch_page("pages/3_upload.py")