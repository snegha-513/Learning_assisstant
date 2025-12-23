import streamlit as st
from utils.llm_service import generate_response
from utils.file_handler import extract_text_from_pdf

st.set_page_config(page_title="AI Learning Assistant", layout="wide")

st.title("🤖 AI-Powered Intelligent Learning Assistant")
st.subheader("Using Generative Language Models")

menu = ["Home", "Chat Tutor", "Concept Explanation", "Summarizer", "Quiz Generator"]
choice = st.sidebar.radio("📌 Choose a Feature", menu)

if choice == "Home":
    st.header("Welcome 👋")
    st.write("""
    This assistant can:
    - 🗣 Answer questions
    - 💡 Explain concepts
    - 📄 Summarize notes or PDFs
    - 📝 Generate quizzes
    """)

elif choice == "Chat Tutor":
    st.header("🗣 AI Tutor")
    query = st.text_input("Ask something:")
    if st.button("Get Answer") and query:
        prompt = f"You are a tutor. Answer simply:\n{query}"
        st.success(generate_response(prompt))

elif choice == "Concept Explanation":
    st.header("💡 Explain Concept")
    topic = st.text_input("Enter topic:")
    level = st.selectbox("Level:", ["Beginner", "Intermediate", "Advanced"])
    if st.button("Explain") and topic:
        prompt = f"Explain '{topic}' at {level} level with examples."
        st.info(generate_response(prompt))

elif choice == "Summarizer":
    st.header("📄 Summarizer")
    file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
    if file:
        if file.type == "application/pdf":
            text = extract_text_from_pdf(file)
        else:
            text = file.read().decode("utf-8")

        st.text_area("Extracted Text", text, height=200)

        if st.button("Generate Summary"):
            prompt = f"Summarize into bullet points:\n{text}"
            st.success(generate_response(prompt))

elif choice == "Quiz Generator":
    st.header("📝 Quiz Generator")
    topic = st.text_input("Topic:")
    count = st.slider("No. of Questions:", 3, 20, 5)
    qtype = st.selectbox("Type:", ["MCQ", "True/False", "Flashcards"])
    if st.button("Generate Quiz") and topic:
        prompt = f"Generate {count} {qtype} questions for '{topic}' with answers."
        st.info(generate_response(prompt))
