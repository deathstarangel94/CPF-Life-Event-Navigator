from openai_client import generate_cpf_advice
from knowledge_retriever import retrieve_knowledge, retrieve_all_knowledge
from pdf_generator import create_pdf
import streamlit as st

if "messages" not in st.session_state:
    st.session_state.messages = []
# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.expander("⚠️ Important Notice").markdown("""
**IMPORTANT NOTICE**

This web application is a prototype developed for educational purposes only.

The information provided here is **NOT intended for real-world usage** and should not be relied upon for making any decisions, especially those related to financial, legal, or healthcare matters.

Furthermore, please be aware that the LLM may generate inaccurate or incorrect information.

You assume full responsibility for how you use any generated output.

Always consult qualified professionals for accurate and personalised advice.
""")
st.set_page_config(
    page_title="CPF Life Event Navigator",
    page_icon="🏠"
)

# --------------------------------------------------
# Header
# --------------------------------------------------
st.title("🏠 CPF Life Event Navigator")

st.write(
    "Welcome! This application provides personalised CPF guidance based on your life event."
)

st.info(
    "💡 Select a life event and answer a few simple questions to receive personalised CPF guidance."
)

# --------------------------------------------------
# Life Event Selection
# --------------------------------------------------
life_event = st.selectbox(
    "Select your life event",
    [
        "💼Starting Work",
        "🏠Buying a Home",
        "💍Getting Married",
        "🏥Healthcare Planning",
        "🌅Retirement Planning"
    ]
)

# --------------------------------------------------
# Basic Information
# --------------------------------------------------
st.write("## Tell us about yourself")

age = st.number_input(
    "Your Age",
    min_value=16,
    max_value=100,
    value=30
)

salary = st.number_input(
    "Gross Monthly Salary (before CPF deductions) ($)",
    min_value=0,
    value=5000,
    step=100
)

# --------------------------------------------------
# Life Event Specific Questions
# --------------------------------------------------

first_home = None
cpf_life = None

if life_event == "🏠Buying a Home":

    st.write("## 🏡 Home Purchase Details")

    first_home = st.radio(
        "Is this your first home purchase?",
        ["Yes", "No"]
    )

elif life_event == "🌅Retirement Planning":

    st.write("## 🌅 Retirement Details")

    cpf_life = st.radio(
        "Are you currently receiving CPF LIFE payouts?",
        ["Yes", "No"]
    )

# --------------------------------------------------
# Generate Advice
# --------------------------------------------------

if st.button("💬 Get Personalised CPF Advice"):

    with st.spinner("🤖 Generating personalised CPF guidance..."):

        # Retrieve knowledge for the selected life event
        knowledge = retrieve_knowledge(life_event)

        # ----------------------------------------------
        # Build User Profile
        # ----------------------------------------------

        user_profile = f"""
Life Event: {life_event}
Age: {age}
Gross Monthly Salary: ${salary:,}
"""

        if first_home is not None:
            user_profile += f"\nFirst Home Purchase: {first_home}"

        if cpf_life is not None:
            user_profile += f"\nReceiving CPF LIFE Payouts: {cpf_life}"

        # ----------------------------------------------
        # Build Prompt
        # ----------------------------------------------

        prompt = f"""
You are an expert CPF Board virtual assistant.

Your role is to help Singapore citizens understand CPF policies during important life events.

Only answer using the official CPF knowledge provided below.

Do NOT invent CPF rules or policies.

If the answer cannot be found in the knowledge provided, politely state that the information is unavailable and recommend referring to the official CPF website.

==================================================
OFFICIAL CPF KNOWLEDGE
==================================================

{knowledge}

==================================================
USER PROFILE
==================================================

{user_profile}

==================================================
Instructions

Use the user's profile to personalise your advice.

Write in a friendly, supportive and conversational tone, similar to a financial adviser speaking to a Singapore citizen.

Use simple English and avoid legal or technical language wherever possible.

Do NOT repeat the same advice in multiple sections.

Use proper Markdown formatting.

Formatting rules:
- Use bullet points instead of long paragraphs.
- Use nested bullet points where appropriate.
- Bold important CPF schemes and key terms.
- Do not leave blank lines between a bullet point and its explanation.
- Keep each bullet point concise.

When listing CPF schemes, use the following format:

- **Scheme Name**
  - Short explanation
  - Why it is relevant to this user

  Do not ask follow-up questions.

Do not offer to perform additional calculations or provide additional assistance.

End your response after the Official CPF Resources section.

==================================================
Please answer using this format:

## 🎯 Summary

Write a short personalised summary (3-4 sentences) explaining how CPF applies to this user's situation.

Avoid generic introductions.

## 📌 CPF Schemes Relevant to You

For each CPF scheme, you MUST use valid Markdown.

Example:

- **Ordinary Account (OA)**
  - Purpose: Used mainly for housing, education and approved investments.
  - Why it matters: Part of your monthly CPF contribution will be credited here.

Repeat this exact Markdown style for every CPF scheme.

Only include schemes that are relevant.

## 💡 Things You Should Know

Provide 3-5 concise bullet points.

Avoid repeating information already explained.


## ✅ Recommended Next Steps

Provide a numbered list of practical actions.

Tailor the recommendations to the user's age and life event.

## 🔗 Official CPF Resources

List the relevant CPF resources mentioned in the knowledge base.
"""

        # ----------------------------------------------
        # Generate Advice
        # ----------------------------------------------

        advice = generate_cpf_advice(prompt)

        # Handle API errors
        if not advice:
            st.error("Unable to generate advice. Please try again.")
            st.stop()

    # --------------------------------------------------
    # Display Results
    # --------------------------------------------------

    st.success("✅ Advice generated successfully!")

    st.write("## 🤖 Personalised CPF Guidance")

    st.write(advice)
    
    pdf_file = create_pdf(advice)

    with open(pdf_file, "rb") as file:

        st.download_button(
            label="📄 Download My CPF Guidance (PDF)",
            data=file,
            file_name="CPF_Guidance_Report.pdf",
            mime="application/pdf"
    )

        st.divider()

        st.write("## 👤 Your Profile")

        st.write(f"**Life Event:** {life_event}")
        st.write(f"**Age:** {age}")
        st.write(f"**Gross Monthly Salary:** ${salary:,}")

    if first_home is not None:
        st.write(f"**First Home Purchase:** {first_home}")

    if cpf_life is not None:
        st.write(f"**Receiving CPF LIFE Payouts:** {cpf_life}")

# ==================================================
# Sidebar CPF Assistant
# ==================================================

st.sidebar.title("💬 CPF Assistant")

st.sidebar.write("""
**Ask our CPF Assistant**

Have a question about CPF? Ask anything related to housing, healthcare, retirement, marriage or starting work.

Responses are based on the official CPF knowledge base.
""")
for message in st.session_state.messages:

    with st.sidebar.chat_message(message["role"]):
        st.markdown(message["content"])
question = st.sidebar.chat_input("Ask a CPF question...")
if question:

    # Save user's message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Show user's message
    with st.sidebar.chat_message("user"):
        st.markdown(question)

    # Assistant reply
    with st.sidebar.chat_message("assistant"):

        with st.spinner("Thinking..."):

            knowledge = retrieve_all_knowledge()

            prompt = f"""
You are the CPF Assistant.

Answer ONLY using the official CPF knowledge below.

If the answer cannot be found in the knowledge, politely tell the user.

=========================
OFFICIAL CPF KNOWLEDGE
=========================

{knowledge}

=========================
QUESTION
=========================

{question}
"""

            answer = generate_cpf_advice(prompt)

            st.markdown(answer)

    # Save assistant's reply
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )