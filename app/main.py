# ---------------- FASTAPI ENDPOINTS ----------------

from fastapi import FastAPI, UploadFile, File, Form
import shutil
import os
from dotenv import load_dotenv
from openai import OpenAI

from app.pdf_loader import load_pdf
from app.vector_store import chunk_text, create_embeddings
from app.rag_pipeline import generate_answer

# ---------------- INIT ----------------

app = FastAPI()
UPLOAD_FOLDER = "data"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------- MEMORY STORAGE ----------------
conversation_history = []


# =================================================
# UPLOAD DOCUMENT (RAG)
# =================================================
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_location = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = load_pdf(file_location)
    chunks = chunk_text(text)
    create_embeddings(chunks)

    return {"message": "File processed and indexed successfully"}


# =================================================
#  ASK QUESTION (RAG)
# =================================================
@app.get("/ask")
async def ask_question(query: str):
    answer = generate_answer(query)
    return {"answer": answer}


# =================================================
#  RESUME VS JOB DESCRIPTION COMPARISON
# =================================================
@app.post("/compare")
async def compare_resume_jd(
    resume: UploadFile = File(...),
    jd: UploadFile = File(...)
):
    resume_path = os.path.join(UPLOAD_FOLDER, resume.filename)
    jd_path = os.path.join(UPLOAD_FOLDER, jd.filename)

    with open(resume_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    with open(jd_path, "wb") as buffer:
        shutil.copyfileobj(jd.file, buffer)

    resume_text = load_pdf(resume_path)
    jd_text = load_pdf(jd_path)

    prompt = f"""
You are an AI career assistant.

Compare the resume and job description.

Return clearly formatted:

1. Matching Skills
2. Missing Skills
3. Improvement Suggestions
4. Match Score (out of 100)

Resume:
{resume_text}

Job Description:
{jd_text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return {"comparison": response.choices[0].message.content}


# =================================================
#  INTERVIEW MODE - GENERATE QUESTION
# =================================================
@app.get("/interview")
async def generate_interview_question(role: str):
    prompt = f"""
You are a technical interviewer.

Generate one challenging interview question for a {role}.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return {"question": response.choices[0].message.content}


# =================================================
#  EVALUATE ANSWER
# =================================================
@app.post("/evaluate")
async def evaluate_answer(
    question: str = Form(...),
    answer: str = Form(...)
):
    prompt = f"""
You are an AI interviewer.

Evaluate the candidate answer.

Return clearly formatted:

1. Score (out of 10)
2. Strengths
3. Weaknesses
4. Improvement Suggestions

Question:
{question}

Answer:
{answer}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return {"evaluation": response.choices[0].message.content}


# =================================================
# CHAT WITH MEMORY
# =================================================
@app.post("/chat")
async def chat_with_memory(message: str = Form(...)):
    global conversation_history

    conversation_history.append(
        {"role": "user", "content": message}
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=conversation_history
    )

    reply = response.choices[0].message.content

    conversation_history.append(
        {"role": "assistant", "content": reply}
    )

    return {"reply": reply}


# =================================================
# ROOT CHECK
# =================================================
@app.get("/")
def home():
    return {"message": "AI Placement Copilot is running 🚀"}