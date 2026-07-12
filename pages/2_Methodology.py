import streamlit as st

st.set_page_config(
    page_title="Methodology",
    page_icon="⚙️"
)

st.title("⚙️ Methodology")

st.write("""
This page explains how the CPF Life Event Navigator works, including the data flow and implementation process 
for the application's two main use cases
""")

st.divider()

# ======================================================
# Use Case 1
# ======================================================

st.header("📌 Use Case 1 – Personalised CPF Guidance")

st.markdown("""
The following flowchart illustrates how personalised CPF guidance is generated based on the user's selected life event and profile.
            
### Process

1. User selects a life event.
2. User enters personal information.
3. Relevant CPF knowledge is retrieved.
4. User profile and knowledge are sent to GPT.
5. GPT generates personalised advice.
6. Advice is displayed.
7. User may download the advice as a PDF.
""")

st.image("images/flowchart1.png", use_container_width=True)

st.divider()

# ======================================================
# Use Case 2
# ======================================================

st.header("💬 Use Case 2 – CPF Assistant Chatbot")

st.markdown("""
The following flowchart illustrates how the CPF Assistant retrieves official CPF knowledge and generates responses to user questions.

### Process

1. User enters a CPF-related question.
2. All CPF knowledge files are retrieved.
3. The chatbot combines the knowledge with the user's question.
4. GPT generates a response using only the official CPF information.
5. Conversation history is maintained during the session.
""")

st.image("images/flowchart2.png", use_container_width=True)

st.divider()

# ======================================================
# Knowledge Retrieval
# ======================================================

st.header("📚 Knowledge Retrieval")

st.markdown("""
The application uses a Retrieval-Augmented Generation (RAG) approach.

Instead of relying on the LLM's internal knowledge, the application:

- Retrieves official CPF information from locally stored Markdown files.
- Supplies the retrieved content together with the user's inputs.
- Instructs GPT to answer only using the supplied knowledge.
- Reduces hallucinations by restricting responses to official CPF sources.
""")

st.divider()

# ======================================================
# Technologies
# ======================================================

st.header("🛠️ Technologies Used")

st.markdown("""
- Python
- Streamlit
- OpenAI GPT API
- Markdown Knowledge Base
- ReportLab (PDF Generation)
""")

st.divider()

st.caption("Developed by Han Yee Kane for the AI Champions Bootcamp Capstone Project.")