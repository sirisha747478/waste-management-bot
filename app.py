import streamlit as st
from gemini_bot import get_response
from prompts import SYSTEM_PROMPT

st.set_page_config(page_title="♻️ Waste Management Bot", page_icon="♻️")
st.title("♻️ Waste Management & Recycling Explainer Bot")
st.write("Ask questions about waste segregation, recycling, composting, and hazardous waste.")

user_input = st.text_input("Enter your question:")

if st.button("Explain"):
    if user_input.strip():
        response = get_response(user_input, SYSTEM_PROMPT)
        st.write(response)
    else:
        st.warning("Please enter a question.")
