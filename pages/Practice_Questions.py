import streamlit as st
from questions import QUESTIONS

st.title("Practice Questions")

role = st.session_state.get("role")

if role is None:
    st.info("Analyze a resume on the main page first.")
else:
    st.subheader(role)
    for number, question in enumerate(QUESTIONS[role], start=1):
        st.write(f"{number}. {question}")