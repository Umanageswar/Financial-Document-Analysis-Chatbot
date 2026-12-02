from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
import faiss
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_community.vectorstores import FAISS

# step 1 : Load tcs pdf file, store into documents
loader = PyPDFLoader('tcs.pdf')
documents = loader.load()
print('Total documents : ',len(documents))

#step 2 : convert document to smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 2000,
    chunk_overlap = 500
)
mychunks = text_splitter.split_documents(documents)
print('Total chunks : ',len(mychunks))

#step 3 : create embedding model
embeddings = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-mpnet-base-v2')

#step 4 : create FAISS Database
index = faiss.IndexFlatL2(len(embeddings.embed_query("hello world")))
vector_store = FAISS(
    embedding_function = embeddings,
    index = index,
    docstore = InMemoryDocstore(),
    index_to_docstore_id = {}
)

#step 5 : store our chunks into vector database
vector_store.add_documents(mychunks)
print("successfully created vector db")

#step 6 : store vector store database permanently
vector_store.save_local("tcs_doc_index")
print("Successfully stored vector db locally")