# Financial-Document-Analysis-Chatbot

Project Overview

The Financial Document Analysis Chatbot is a Generative AI-based application that allows users to interact with TCS (Tata Consultancy Services) financial documents through a chatbot interface.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from the preloaded TCS financial document and generate meaningful answers to user questions using a Large Language Model (LLM).

Users can ask questions related to the financial information in the document without manually searching through lengthy PDF files.

Note: This project is specifically built using TCS financial documents. The document is fixed during project development and cannot be changed dynamically through the application. To use a different financial document, the project needs to be configured and rebuilt with the new document.

Technologies Used

Python: Backend programming.

Flask: Web application framework.

LangChain: Building the RAG pipeline and handling document processing.

PyPDFLoader: Extracting text from the TCS financial PDF document.

RecursiveCharacterTextSplitter: Splitting extracted text into manageable chunks.

Hugging Face Embeddings: all-mpnet-base-v2 for generating text embeddings.

FAISS: Storing embeddings and performing similarity searches.

Groq LLM: Generating responses based on retrieved document context.

HTML & CSS: Designing the chatbot interface.

Working Process

Document Loading: The predefined TCS financial PDF document is loaded using PyPDFLoader.

Text Extraction: Text content is extracted from the PDF document.

Text Splitting: The extracted text is divided into smaller chunks using RecursiveCharacterTextSplitter with a chunk size of 2000 and overlap of 500.

Embedding Generation: Hugging Face's all-mpnet-base-v2 model converts the text chunks into vector embeddings.

Vector Storage: FAISS stores the generated embeddings for efficient similarity-based retrieval.

Question Processing: When a user enters a question, the system searches for relevant information in the FAISS vector store.

Response Generation: The retrieved document context is passed to the Groq LLM, which generates a relevant response.

Answer Display: The generated answer is displayed to the user through the Flask chatbot interface.

Key Features

AI-powered question answering.

Analysis of predefined TCS financial documents.

Retrieval-Augmented Generation (RAG) implementation.

Semantic search using FAISS vector database.

Context-aware responses using Groq LLM.

Interactive chatbot interface.

Automated PDF text extraction and processing.

Application Use Cases

Users can ask questions such as:

What is the financial performance of TCS?

Summarize the financial information in the document.

What are the key financial highlights?

Explain the revenue-related information.

What important financial details are mentioned in the document?

Project Limitation

This application is designed specifically for the predefined TCS financial document. Users cannot upload or switch to another financial document dynamically. Using a different document requires updating the document source and rebuilding the document-processing and vector-storage components.

Author

Ganji Uma Nageswar
