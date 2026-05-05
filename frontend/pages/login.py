import streamlit as st
from utils.api import login

st.title("🔐 Login")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):

    res = login(username, password)

    if "access_token" in res:
        st.success("Login successful")

        st.session_state["token"] = res["access_token"]
        st.session_state["user"] = res

    else:
        st.error("Login failed")

st.json(st.session_state.get("user"))