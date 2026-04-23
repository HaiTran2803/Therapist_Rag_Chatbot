import streamlit as st
import requests
import uuid

API_URL = "http://localhost:8000/chat"

if "user_id" not in st.session_state:
    st.session_state.user_id = str(uuid.uuid4())

st.title("🧠 AI Therapist :man_health_worker:")
st.header("How are you today?")

user_input = st.chat_input("Talk to me...")

if user_input:
    try:
        #call api
        response = requests.post(API_URL, json={
            "user_id": st.session_state.user_id,
            "message": user_input
        })
        response.raise_for_status()
        res = response.json()
        st.chat_message("user").write(user_input)
        with st.chat_message("assistant"):
            st.write(res["response"])
            st.caption(f"Emotion detected: {res['emotion']}")
    except Exception as e:
        st.error(f"Lỗi kết nối: {e}")

#