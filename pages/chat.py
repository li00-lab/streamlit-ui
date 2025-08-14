# pages/1_Chat.py
import streamlit as st

st.set_page_config(page_title="Chat", page_icon="💬", layout="wide")


# Read user from query params or session
qp = st.query_params
user = qp.get("user", [None])
user = user[0] if isinstance(user, list) else user
if not user:
    user = st.session_state.get("user")

# If no user info, send back to Home
if not user:
    st.warning("No user found. Redirecting to Home…")
    st.switch_page("app.py")

# Page title and subtitle
st.title("Chat")
st.caption(f"Signed in as **{user}**")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! How can I help today?"}
    ]

# Render history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
prompt = st.chat_input("Type a message…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Echo-style assistant reply (replace with your model/backend call)
    reply = f"You said: **{prompt}**"
    st.session_state.messages.append({"role": "assistant", "content": reply})

    # Re-render the newest two messages right away
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        st.markdown(reply)
