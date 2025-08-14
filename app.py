# app.py
import streamlit as st


st.set_page_config(page_title="Home", page_icon="👋", layout="centered")

st.title("Welcome")
st.write("Click login to jump into chat.")
# Simple "fake login": type a username then hit the button.
username = st.text_input("Username or email", placeholder="e.g. li@example.com")

# Keep the page clean if already logged in
if "user" in st.session_state and not username:
    username = st.session_state["user"]

login_clicked = st.button("Login", type="primary", use_container_width=True)

if login_clicked:
    if not username:
        st.warning("Please enter a username before logging in.")
        st.stop()

    # Save to session
    st.session_state["user"] = username

    # Put user in the URL query string
    st.query_params.update({"user": username})

    # Go to the Chat page
    st.switch_page("pages/chat.py")
