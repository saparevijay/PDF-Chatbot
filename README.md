# 📄 PDF Chatbot using Gemini AI

An AI-powered PDF Chatbot that enables users to upload PDF documents and interact with them using natural language questions. The application leverages Gemini AI, LangChain, and FAISS vector search to provide accurate, context-aware responses based on the content of uploaded PDF files.

🔗 Live Demo: https://ask-pdfbot.streamlit.app/

---

## 🚀 Features

- Upload PDF documents
- Extract and process PDF content
- Intelligent text chunking for efficient retrieval
- Semantic search using FAISS vector database
- Ask questions in natural language
- Context-aware responses powered by Gemini AI
- User-friendly Streamlit web interface
- Retrieval-Augmented Generation (RAG) architecture

---

## 🏗️ Architecture

PDF Upload
↓
Text Extraction (pdfplumber)
↓
Text Chunking (LangChain)
↓
Embeddings Generation (Gemini Embeddings)
↓
FAISS Vector Store
↓
Similarity Search
↓
Gemini AI Response Generation
↓
User Interface (Streamlit)

---

## 🛠️ Technology Stack

### Frontend
- Streamlit

### AI & LLM
- Google Gemini AI
- LangChain

### Vector Database
- FAISS (Facebook AI Similarity Search)

### PDF Processing
- PDFPlumber

### Programming Language
- Python

---

## 📂 Project Structure

```text
PDF-Chatbot/
│
├── chatbot.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── .streamlit/
│   └── secrets.toml
│
└── venv/ (Excluded from Git)
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/<your-username>/<repository-name>.git
```

```bash
cd <repository-name>
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Gemini API Key

Create a file:

```text
.streamlit/secrets.toml
```

Add:

```toml
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY"
```

Or use environment variables:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

⚠️ Never commit API keys to GitHub.

---

## ▶️ Run the Application

```bash
streamlit run chatbot.py
```

Application will be available at:

```text
http://localhost:8501
```

---

## 📋 Requirements

```txt
streamlit
pdfplumber
langchain
langchain-core
langchain-community
langchain-text-splitters
langchain-google-genai
google-genai
faiss-cpu
```

---

## 💡 Usage

1. Launch the application.
2. Upload a PDF document.
3. Wait for document processing.
4. Enter your question.
5. Receive an AI-generated response based on the PDF content.

---

## 🔒 Security

- API keys should be stored in Streamlit Secrets or Environment Variables.
- Never expose credentials in source code.
- Sensitive files are excluded using `.gitignore`.

---

## 🌐 Live Application

### Streamlit Cloud Deployment

🔗 https://ask-pdfbot.streamlit.app/

---

## 📈 Future Enhancements

- Multi-PDF support
- Chat history
- Download conversation as PDF
- OCR support for scanned PDFs
- Multi-language question answering
- User authentication
- Azure/OpenAI model integration

---

## 👨‍💻 Author

**Sapare Vijay Kanth**

- GitHub: https://github.com/saparevijay
- LinkedIn: https://linkedin.com/in/saparevijay
- Email: saparevijay12@gmail.com

---

## 📜 License

Copyright © 2026 Sapare Vijay Kanth.

All Rights Reserved.

This project is developed and maintained by Sapare Vijay Kanth. Unauthorized copying, distribution, or modification of this project without permission is prohibited.

---

## 🙏 Acknowledgements

- Google Gemini AI
- LangChain
- FAISS
- Streamlit
- PDFPlumber

---

### Built with ❤️ by Sapare Vijay Kanth
