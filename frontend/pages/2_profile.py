import streamlit as st
from utils.api import get_profile

st.title("👤 Profile")

token = st.session_state.get("token")

if not token:
    st.warning("Please login first")
else:
    data = get_profile(token)
    st.json(data)