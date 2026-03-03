import streamlit as st
import requests

def apply_theme(selected):
    st.markdown("""
    <style>
    .stApp {
        background-color: #0F172A;
        color: white;
    }

    h1, h2, h3 {
        color: #38BDF8;
    }

    div.stButton > button {
        background-color: #2563EB;
        color: white;
        border-radius: 8px;
        border: none;
    }

    div.stTextInput > div > div > input,
    div.stTextArea textarea {
        background-color: #1E293B;
        color: white;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }
    </style>
    """, unsafe_allow_html=True)

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Placement Copilot", layout="wide")

st.title(" AI Placement Preparation Copilot")

menu = st.sidebar.selectbox(
    "Choose Feature",
    [
        "Upload Document",
        "Ask Question (RAG)",
        "Resume vs JD Compare",
        "Interview Mode",
        "Evaluate Answer",
        "Chat with Memory"
    ]
)

apply_theme(menu)

# =================================================
# 1️ Upload Document
# =================================================
if menu == "Upload Document":
    st.header("📄 Upload PDF for RAG")

    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

    if uploaded_file:
        files = {"file": uploaded_file}
        response = requests.post(f"{BASE_URL}/upload", files=files)

        if response.status_code == 200:
            st.success("Document indexed successfully ")
        else:
            st.error("Upload failed ")


# =================================================
# 2️ Ask Question (RAG)
# =================================================
elif menu == "Ask Question (RAG)":
    st.header("❓ Ask Question from Uploaded Docs")

    query = st.text_input("Enter your question")

    if st.button("Ask"):
        response = requests.get(
            f"{BASE_URL}/ask",
            params={"query": query}
        )

        if response.status_code == 200:
            st.write("### 🤖 Answer:")
            st.write(response.json()["answer"])
        else:
            st.error("Something went wrong ❌")


# =================================================
# 3️ Resume vs JD Comparison
# =================================================
elif menu == "Resume vs JD Compare":
    st.header("📊 Resume vs Job Description Analysis")

    resume_file = st.file_uploader("Upload Resume PDF", type=["pdf"])
    jd_file = st.file_uploader("Upload Job Description PDF", type=["pdf"])

    if st.button("Compare"):
        if resume_file and jd_file:
            files = {
                "resume": resume_file,
                "jd": jd_file
            }

            response = requests.post(
                f"{BASE_URL}/compare",
                files=files
            )

            if response.status_code == 200:
                st.write("### 📈 Analysis Result:")
                st.write(response.json()["comparison"])
            else:
                st.error("Comparison failed ❌")
        else:
            st.warning("Please upload both files.")


# =================================================
# 4️ Interview Mode
# =================================================
elif menu == "Interview Mode":
    st.header("🎤 Generate Interview Question")

    role = st.text_input("Enter Role (e.g., Data Engineer, ML Engineer)")

    if st.button("Generate Question"):
        response = requests.get(
            f"{BASE_URL}/interview",
            params={"role": role}
        )

        if response.status_code == 200:
            st.write("### 🧠 Interview Question:")
            st.write(response.json()["question"])
        else:
            st.error("Error generating question ❌")


# =================================================
# 5️ Evaluate Answer
# =================================================
elif menu == "Evaluate Answer":
    st.header("📋 Evaluate Your Answer")

    question = st.text_area("Enter Interview Question")
    answer = st.text_area("Enter Your Answer")

    if st.button("Evaluate"):
        response = requests.post(
            f"{BASE_URL}/evaluate",
            data={"question": question, "answer": answer}
        )

        if response.status_code == 200:
            st.write("### 📊 Evaluation:")
            st.write(response.json()["evaluation"])
        else:
            st.error("Evaluation failed ❌")


# =================================================
# 6️ Chat with Memory
# =================================================
elif menu == "Chat with Memory":
    st.header("💬 Chat with AI")

    user_input = st.text_input("Enter your message")

    if st.button("Send"):
        response = requests.post(
            f"{BASE_URL}/chat",
            data={"message": user_input}
        )

        if response.status_code == 200:
            st.write("### 🤖 AI Reply:")
            st.write(response.json()["reply"])
        else:
            st.error("Chat failed ❌")