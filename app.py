'''
    This file contains real time job
    a REST API that accepts question from postman
    note : question should be in json format

    step 1 : Read question
    step 2 : Load embedding model
    step 3 : load faiss db -> tcs_doc_index
    step 4 : ask question to faiss db, get relevant chunk
    step 5 : make prompt with question and context
    step 6 : pass prompt to any free LLM(Groq)
    step 7 : once we get answer from LLM, return answer to POSTMAN 
'''
from flask import Flask
from flask import request
from flask import jsonify
from flask import render_template
from langchain_huggingface import HuggingFaceEmbeddings
import faiss
from langchain_community.vectorstores import FAISS
from groq import Groq
import os

app = Flask(__name__)

#step 2 : Load embedding model
embeddings = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-mpnet-base-v2')
#step 3 : load faiss db -> tcs_doc_index
new_vector_store = FAISS.load_local(
    "tcs_doc_index",embeddings,allow_dangerous_deserialization=True
)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/tcs",methods = ["POST"])
def tcs_chatbot_api() :

    #step 1 : Read question
    data = request.get_json()
    question = data.get("tcs_question")

    #step 2 and 3 will be written outside the function so we will not load embedding everytime we ask question

    #step 4 : ask question to faiss db, get relevant chunk
    context = new_vector_store.similarity_search(question,k = 1)

    #step 5 : make prompt with question and context
    prompt = f'''
                I am going to ask question. Please answer based on given context.
                If you dont get answer from the context Tell me i dont know the answer.

                question : {question}
                context :  {context}
                '''

    #step 6 : pass prompt to any free LLM(Groq)
    os.environ['GROQ_API_KEY'] = 'Your-API-KEY'
    client = Groq()
    response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
        ],temperature=0.3
    )

    return jsonify(
        {
            "groq_response" : str(response.choices[0].message.content)
        }
    )

if __name__ == "__main__" :
    app.run(debug=True)
