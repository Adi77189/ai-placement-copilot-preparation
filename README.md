## AI Placement Preparation Copilot
An end-to-end GENAI-powered placement preparation system built using :
- FASTAPI:Python framework used for (Backend)
- OpenAI:Models used are  **text-embedding-3-small** and **gpt-4o-mini**
- FAISS:(Persistent RAG)
- PDF Processing
- Conversation Memory
- Streamlit (Frontend UI)

## Features

### 1 Persistent RAG System
- Upload PDFs (Resume, Projects, Notes)
- Automatic chunking & embedding
- FAISS vector indexing
- Semantic retrieval-based Q&A


### 2️ Resume vs Job Description Analyzer
- Skill matching
- Missing skill detection
- Improvement suggestions
- Match score (out of 100)


### 3️ AI Interview Mode
- Generate role-based interview questions
- Evaluate candidate answers
- Provide strengths, weaknesses & improvement tips
- Score answers (out of 10)


### 4️ Chat with Memory
- Conversational AI
- Maintains session history
- ChatGPT-like interaction


### 5️ Modern UI
- Streamlit frontend
- Dark SaaS-style theme
- Interactive feature selection

---

## 📸 Application Screenshots

<p align="center">
  <img src="screenshots/upload.png" width="800">
</p>

<p align="center">
  <img src="screenshots/chat.png" width="800">
</p>

<p align="center">
  <img src="screenshots/compare.png" width="800">
</p>

---

##  System Architecture
User → Streamlit UI → FastAPI Backend
↓
PDF Loader + Chunking
↓
OpenAI Embeddings
↓
FAISS Index
↓
Retrieval
↓
GPT Response

---

##  Setup Instructions

Follow the steps below to run the project locally.

---

### 🔹 1. Clone the Repository

```bash
git clone https://github.com/Adi77189/ai-placement-copilot-preparation.git
cd ai-placement-copilot

🔹 2. Create and Activate Virtual Environment

    2.1 For Windows:
    python -m venv venv
    venv\Scripts\activate

    2.2 For Mac/Linux:
    python3 -m venv venv
    source venv/bin/activate

🔹 3. Install Dependencies
    pip install -r requirements.txt

🔹 4. Configure Environment Variables

    Create a .env file in the root directory and add:
    OPENAI_API_KEY=your_openai_api_key_here


Note: The .env file is ignored via .gitignore for security reasons.

Running the Application

🔹 5. Start Backend Server (FastAPI)
    uvicorn app.main:app --reload

🔹 6. Start Frontend (Streamlit UI)
    Open a new terminal window and run:
    streamlit run frontend.py

```
---

##  Persistent RAG Explained

- First upload → embeddings stored
- FAISS index saved to disk
- On server restart → index reloads automatically
- No need to upload again

---

##  Tech Stack

| Layer | Technology |
|--------|------------|
| Backend | FastAPI |
| LLM | GPT-4o-mini |
| Embeddings | text-embedding-3-small |
| Vector DB | FAISS |
| Frontend | Streamlit |
| Storage | Local Persistent |

---

##  Security Best Practices

- `.env` ignored via `.gitignore`
- API keys not committed
- FAISS index not pushed to GitHub

---

## Future Improvements

- User authentication
- PostgreSQL integration
- Docker deployment
- AWS deployment
- Structured JSON outputs
- PDF report export

---

##  Author

Aditya Bhadauria  
AI & Data Science Engineer  

---

## If You Like This Project

Give it a star ⭐
