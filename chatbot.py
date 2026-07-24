import os

from dotenv import load_dotenv

import google.generativeai as genai



from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.vectorstores import FAISS



# ==============================
# Load Environment Variables
# ==============================


load_dotenv()



API_KEY = os.getenv(
    "GOOGLE_API_KEY"
)



if API_KEY is None:

    raise Exception(
        "Gemini API key missing. Add it in .env file"
    )



genai.configure(

    api_key=API_KEY

)



model = genai.GenerativeModel(
    "gemini-2.5-flash"
)
# ==============================
# Load Embeddings
# ==============================


embeddings = HuggingFaceEmbeddings(

    model_name=
    "sentence-transformers/all-MiniLM-L6-v2"

)



# ==============================
# Load FAISS
# ==============================


db = FAISS.load_local(

    "vector_store",

    embeddings,

    allow_dangerous_deserialization=True

)




# ==============================
# Chat Function
# ==============================


def ask_bot(question):


    results = db.similarity_search_with_score(

        question,

        k=3

    )



    context = ""



    for document, score in results:


        context += (

            document.page_content

            +

            "\n\n"

        )



    prompt = f"""

You are SafeX AI Assistant.

Your job is to answer questions about SafeX Solutions.


Rules:

1. Use ONLY the provided information.
2. Do not invent information.
3. If information is unavailable,
say:

"I don't have enough information.
Please contact SafeX directly."


Context:

{context}



User Question:

{question}

"""



    response = model.generate_content(

        prompt

    )



    return response.text