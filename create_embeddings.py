import json

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.vectorstores import FAISS



documents = []



# ==============================
# Load website data
# ==============================

with open(
    "data/safex_data.json",
    encoding="utf-8"
) as file:

    website_data = json.load(file)



for page in website_data:

    documents.append(
        page["content"]
        +
        "\nSOURCE:"
        +
        page["url"]
    )



# ==============================
# Load FAQ data
# ==============================

with open(
    "data/faq.json",
    encoding="utf-8"
) as file:

    faq_data = json.load(file)



for item in faq_data:

    documents.append(

        item["question"]
        +
        "\n"
        +
        item["answer"]

    )



# ==============================
# Text splitting
# ==============================


splitter = RecursiveCharacterTextSplitter(

    chunk_size=500,

    chunk_overlap=100

)



chunks = []



for document in documents:

    split = splitter.split_text(
        document
    )

    chunks.extend(
        split
    )



print(
    "Total chunks:",
    len(chunks)
)



# ==============================
# Embedding Model
# ==============================


embeddings = HuggingFaceEmbeddings(

    model_name=
    "sentence-transformers/all-MiniLM-L6-v2"

)



# ==============================
# FAISS Database
# ==============================


db = FAISS.from_texts(

    chunks,

    embeddings

)



db.save_local(

    "vector_store"

)



print(
    "FAISS vector database created successfully"
)