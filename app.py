import streamlit as st
import json
from rapidfuzz import process

st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")

st.title("🤖 AI FAQ Chatbot")

st.markdown("""
Ask a question and the chatbot will find the closest answer from the FAQ database.
""")

question = st.text_input(
    "Ask your question",
    placeholder="Example: How can I enroll?"
)

with open("faq.json", "r") as file:
    faq_data = json.load(file)

import json
from rapidfuzz import process

questions = [item["question"] for item in faq_data]

if question:

    best_match = process.extractOne(question, questions)

    if best_match[1] >= 80:

        for item in faq_data:

            if item["question"] == best_match[0]:

                st.success("Answer")
                st.chat_message("user").write(question)
                st.chat_message("assistant").write(item["answer"])
                break

    else:

        st.error("Sorry, I couldn't find an answer.")