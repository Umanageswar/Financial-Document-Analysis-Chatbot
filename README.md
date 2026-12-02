# 💰 Financial Document Analysis Chatbot

An AI-powered chatbot that enables users to interact with **TCS (Tata Consultancy Services) financial documents** and retrieve relevant financial information through natural language questions.

---

## 📌 About the Project

The Financial Document Analysis Chatbot is a Generative AI application developed using **Retrieval-Augmented Generation (RAG)**.

It processes a predefined TCS financial PDF document, retrieves relevant information based on user queries, and generates context-aware responses using a Large Language Model (LLM).

Instead of manually searching through lengthy financial documents, users can simply ask questions and receive relevant answers through an interactive chatbot interface.

> **Note:** This project is specifically developed using predefined TCS financial documents. The document cannot be changed dynamically through the application. To work with a different document, the document source and processing components must be updated and the project must be rebuilt.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|:---|:---|
| Python | Backend programming |
| Flask | Web application framework |
| LangChain | RAG pipeline and document processing |
| PyPDFLoader | PDF text extraction |
| RecursiveCharacterTextSplitter | Text chunking |
| Hugging Face Embeddings | Text embedding generation |
| FAISS | Vector storage and similarity search |
| Groq LLM | AI response generation |
| HTML & CSS | User interface |

---

## ⚙️ How It Works

The application follows a Retrieval-Augmented Generation (RAG) architecture.

1. **Document Loading:** Loads the predefined TCS financial PDF using PyPDFLoader.
2. **Text Extraction:** Extracts textual information from the PDF.
3. **Text Splitting:** Splits the extracted content into smaller chunks using RecursiveCharacterTextSplitter.
4. **Embedding Generation:** Generates vector embeddings using the `all-mpnet-base-v2` model.
5. **Vector Storage:** Stores the embeddings in the FAISS vector database.
6. **Similarity Search:** Retrieves relevant document chunks based on the user's question.
7. **Response Generation:** Passes the retrieved context to the Groq LLM to generate an answer.
8. **Answer Display:** Displays the generated response through the Flask chatbot interface.

---

## 🔑 Key Features

- 🤖 AI-powered question answering
- 📄 Predefined TCS financial document analysis
- 🔍 Semantic search using FAISS
- 🧠 Retrieval-Augmented Generation (RAG)
- 💬 Context-aware responses using Groq LLM
- ⚡ Fast information retrieval
- 🌐 Interactive chatbot interface

---

## 💡 Example Questions

Users can interact with the chatbot by asking questions such as:

- What is the financial performance of TCS?
- Summarize the financial information in the document.
- What are the key financial highlights?
- Explain the revenue-related information.
- What important financial details are mentioned in the document?

---

## ⚠️ Project Limitation

This application works with a predefined TCS financial document. It does not support dynamically uploading or switching documents through the chatbot interface.

To analyze another financial document, the document source must be replaced and the document processing, embedding generation, and FAISS vector storage components must be rebuilt.

---

## 👨‍💻 Author

**Ganji Uma Nageswar**

*Generative AI | Python | Flask | RAG*
