# 📄 AI PDF RAG Chatbot

An AI-powered PDF Question Answering chatbot built using **LangChain**, **Google Gemini**, **FAISS**, **HuggingFace Embeddings**, and **Streamlit**. The application implements **Retrieval-Augmented Generation (RAG)** to answer user questions based on the contents of uploaded PDF documents.

---

## 🚀 Features

- 📄 Load and process PDF documents
- ✂️ Intelligent text chunking
- 🔍 Semantic search using FAISS
- 🤖 Google Gemini-powered responses
- 🧠 HuggingFace sentence embeddings
- 💬 Interactive Streamlit chatbot
- ⚡ Fast document retrieval using RAG

---

## 🛠 Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| LLM | Google Gemini |
| Framework | LangChain |
| Embeddings | HuggingFace (all-MiniLM-L6-v2) |
| Vector Database | FAISS |
| Frontend | Streamlit |
| PDF Processing | PyPDF |
| Environment | Python Virtual Environment |

---

## 📂 Project Structure

```
AI-PDF-RAG-Chatbot
│
├── app.py
├── ingest.py
├── requirements.txt
├── README.md
├── .env.example
│
├── config/
├── chains/
├── utils/
├── data/
└── vectorstore/
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/Rahul-rk2611/AI-PDF-RAG-Chatbot.git
```

### Navigate to the project

```bash
cd AI-PDF-RAG-Chatbot
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```env
GOOGLE_API_KEY=your_api_key_here
```

### Build the vector database

```bash
python ingest.py
```

### Run the chatbot

```bash
streamlit run app.py
```

---

## 📌 How It Works

```
PDF
   │
   ▼
PyPDFLoader
   │
   ▼
Text Splitter
   │
   ▼
HuggingFace Embeddings
   │
   ▼
FAISS Vector Database
   │
   ▼
Retriever
   │
   ▼
Google Gemini
   │
   ▼
Answer
```

---

## 📷 Demo

Add screenshots of your application here.

---

## 🔮 Future Enhancements

- Multiple PDF support
- PDF upload through UI
- Chat history
- Source citations
- Cloud deployment
- Authentication

---

## 👨‍💻 Author

**Rahul K**

- GitHub: https://github.com/Rahul-rk2611

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
