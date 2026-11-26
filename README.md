
# 📚 Advanced RAG AI Assistant

### Your Intelligent PDF Research Companion

An AI-powered PDF Question Answering Application built using Retrieval-Augmented Generation (RAG). It allows users to upload PDF documents and ask questions based on their content. The application retrieves relevant information from uploaded documents and generates accurate answers using Google's Gemini AI.

---

## 🚀 Project Overview

The Advanced RAG AI Assistant is designed to make reading and understanding PDF documents easier.

Users can upload one or multiple PDF files and ask questions in natural language. The system processes the documents, divides the extracted text into smaller chunks, generates embeddings, and stores them in a FAISS vector database.

When a user asks a question, the application retrieves relevant document information and uses Gemini AI to generate an answer based on the available PDF content.

---

## ✨ Features

- 📄 Upload PDF Documents
- 📚 Support for Multiple PDF Files
- 🤖 AI-Powered Question Answering
- 🔍 Semantic Search using Vector Embeddings
- ⚡ Fast Document Retrieval using FAISS
- 💬 Interactive Chat Interface
- 🗑️ Clear Chat History
- 🌙 Dark Mode
- ☀️ Light Mode
- 📌 Display Retrieved Source Documents

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main Programming Language |
| Streamlit | Web Application Interface |
| Google Gemini AI | AI Answer Generation |
| LangChain | RAG Pipeline Integration |
| FAISS | Vector Database |
| PyPDF | PDF Text Extraction |
| Google Generative AI Embeddings | Text Embeddings |
| python-dotenv | Environment Variable Management |

---

## ⚙️ System Requirements

- Windows / Linux / macOS
- Python 3.12
- Visual Studio Code
- Internet Connection
- Google Gemini API Key

---

## 📂 Project Structure

```text
RAG_Application/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── embeddings.py
│   └── rag_pipeline.py
│
├── data/
│   └── uploaded_pdfs/
│
└── venv/
```

Note: The virtual environment and uploaded PDF files are not included in the GitHub repository.

---

## 🔧 Installation Guide

### 1. Clone the Repository

```bash
git clone https://github.com/divuchaudhari11/Advanced-RAG-Application.git
```

### 2. Open the Project Folder

```bash
cd Advanced-RAG-Application
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Configure Google Gemini API Key

Create a `.env` file in the project root directory.

Add your API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

Replace `your_google_api_key` with your own Google Gemini API key.

Never upload your API key or `.env` file to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

---

## 📖 How to Use

1. Open the Advanced RAG AI Assistant.
2. Upload one or more PDF documents.
3. Wait for document processing to complete.
4. Enter your question in the chat interface.
5. The AI retrieves relevant information from the uploaded PDFs.
6. Gemini AI generates an answer based on the retrieved content.
7. View the answer and its source information.

---

## 🧠 Working of RAG

The application follows these main steps:

1. **Document Loading:** Extract text from uploaded PDF files.
2. **Text Splitting:** Divide extracted text into smaller chunks.
3. **Embedding Generation:** Convert text chunks into numerical vectors.
4. **Vector Storage:** Store embeddings in the FAISS vector database.
5. **Question Processing:** Receive the user's question.
6. **Similarity Search:** Retrieve relevant document chunks.
7. **Answer Generation:** Use Gemini AI to generate an answer using the retrieved context.

---

## 🌐 Live Application

**Advanced RAG AI Assistant:**

https://divesh-rag-assistant.streamlit.app

---

## 🔮 Future Improvements

- Permanent PDF Document Storage
- Persistent Chat History
- Improved Document Management
- Support for More Document Formats
- Better Retrieval Accuracy
- User Authentication

---

## 👨‍💻 Developer

**Project Name:** Advanced RAG AI Assistant

**Domain:** Artificial Intelligence / Data Science

**Programming Language:** Python

**Project Type:** AI-Based Web Application

---

## 📜 License

This project is created for educational and learning purposes.
