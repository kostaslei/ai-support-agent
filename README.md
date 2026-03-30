# 🤖 AI Customer Support Agent (RAG)

An AI-powered customer support system that answers user questions based on company documents using **Retrieval-Augmented Generation (RAG)**.

This project demonstrates how to build a real-world AI backend that combines semantic search with LLMs to provide accurate, context-aware responses.

---

## 🚀 Features

- 📄 Document upload and processing
- ✂️ Intelligent text chunking
- 🧠 Semantic search using embeddings
- 🔍 Context retrieval based on user queries
- 🤖 LLM-powered answer generation
- 📚 Source transparency (returns relevant document chunks)
- 🧾 Structured API with FastAPI

---

## 🧠 How It Works

This project implements a **RAG (Retrieval-Augmented Generation)** pipeline:

```
Upload → Chunk → Embed → Store
↓
Question → Retrieve → LLM → Answer
```


### Flow:
1. Documents are uploaded and split into chunks
2. Each chunk is converted into embeddings (vector representation)
3. Embeddings are stored in memory
4. User asks a question
5. System retrieves the most relevant chunks
6. LLM generates an answer using only the retrieved context

---

## 🛠️ Tech Stack

- FastAPI (backend API)
- OpenAI API (LLM for answer generation)
- sentence-transformers (embeddings)
- NumPy (vector similarity)
- Python

---

## 📦 Project Structure

```
ai-support-agent/
│
├── app/
│ ├── main.py
│ ├── routes/
│ │ ├── ask.py
│ │ └── upload.py
│ │
│ ├── services/
│ │ ├── chunking.py
│ │ ├── embeddings.py
│ │ ├── retrieval.py
│ │ ├── llm.py
│ │ ├── store.py
│
├── data/
│ └── support.txt
│
├── requirements.txt
└── README.md
```

---

## ▶️ Getting Started

### 1. Clone the repository

```
git clone https://github.com/kostaslei/ai-support-agent.git
cd ai-support-agent
```

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Set your API key

```
export OPENAI_API_KEY="your_api_key_here"
```

### 5. Run the server

```
uvicorn app.main:app --reload
```

### 6. Open API docs

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Example Usage
### Upload document

Use ```/upload``` endpoint to upload a ```.txt``` file.

---

## Ask a question

POST ```/ask```

```json
{
  "question": "What is the refund policy?"
}
```

### Example response

```json
{
  "answer": "Customers are eligible for a full refund within 30 days of purchase...",
  "sources": [
    {
      "preview": "Customers are eligible for a full refund within 30 days..."
    }
  ]
}
```

---

## 🧠 Key Concepts Demonstrated
- Retrieval-Augmented Generation (RAG)
- Embeddings & semantic search
- Cosine similarity
- Prompt engineering
- Backend system design for AI applications

--- 

## ⚠️ Limitations
- In-memory vector storage (data resets on restart)
- No authentication
- No persistent database
- Basic chunking strategy

---

## 🚀 Future Improvements
- Add persistent vector database (FAISS / Chroma)
- Dockerize the application
- Add frontend UI
- Implement user authentication
- Improve chunking strategy (semantic chunking)
- Add evaluation metrics

---

## 📬 Contact

Feel free to reach out if you have questions or feedback!
