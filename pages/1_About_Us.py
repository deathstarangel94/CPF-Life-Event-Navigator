import streamlit as st

st.set_page_config(
    page_title="About Us",
    page_icon="ℹ️"
)

st.title("ℹ️ About CPF Life Event Navigator")

st.write("""
## Project Overview

The **CPF Life Event Navigator** is an AI-powered web application developed as part of the **AI Champions Bootcamp Capstone Project**.

The application aims to help Singapore citizens better understand CPF policies by providing personalised guidance based on different life events. Instead of searching across multiple CPF webpages, users can receive customised explanations through an interactive interface powered by a Large Language Model (LLM).
""")

st.write("---")

st.header("🎯 Project Objectives")

st.markdown("""
The project aims to:

- Provide personalised CPF guidance based on a user's life event and profile.
- Consolidate official CPF information into a single, easy-to-use platform.
- Improve understanding of CPF policies through AI-generated explanations.
- Allow users to ask follow-up questions using an interactive chatbot.
- Present information in a clear and user-friendly format.
""")

st.write("---")

st.header("✨ Key Features")

st.markdown("""
- Personalised CPF guidance for different life events
- Interactive Streamlit web interface
- AI-powered explanations using OpenAI GPT
- Knowledge base built from official CPF resources
- Sidebar chatbot for follow-up CPF questions
- Download personalised advice as a PDF report
""")

st.write("---")

st.header("📚 Official Data Sources")

st.markdown("""
The application uses publicly available information published by the **Central Provident Fund (CPF) Board**.

Knowledge has been curated from official CPF webpages covering:

- CPF Contributions
- Home Ownership
- Account Services
- Healthcare Financing
- Retirement Income

These official resources are stored in a local knowledge base and provided to the LLM to improve response accuracy and reduce hallucinations.
""")

st.write("---")

st.header("🛠️ Technologies Used")

st.markdown("""
- Python
- Streamlit
- OpenAI GPT API
- Markdown Knowledge Base
- ReportLab (PDF Generation)
""")

st.write("---")

st.caption("""
Developed by Han Yee Kane

This application is a prototype developed for educational purposes as part of the AI Champions Bootcamp Capstone Project.
""")