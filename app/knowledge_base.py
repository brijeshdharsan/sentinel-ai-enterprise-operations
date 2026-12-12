
import os
import chromadb
from pypdf import PdfReader
from pathlib import Path

KNOWLEDGE_FOLDER = "knowledge_base"

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="sentinel_company_knowledge"
)


def load_documents():

    documents = []
    ids = []

    for filename in os.listdir(KNOWLEDGE_FOLDER):

        file_path = os.path.join(
            KNOWLEDGE_FOLDER,
            filename
        )

        if filename.endswith(".txt"):

            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()

            documents.append(text)
            ids.append(filename)

        elif filename.endswith(".pdf"):

            reader = PdfReader(file_path)

            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

            documents.append(text)
            ids.append(filename)

    return documents, ids


def index_knowledge():

    documents, ids = load_documents()

    if not documents:
        return "No documents found."

    collection.upsert(
        documents=documents,
        ids=ids
    )

    return f"{len(documents)} documents indexed successfully."

def search_knowledge(query: str):

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    documents = results.get("documents", [[]])[0]

    return "\n\n".join(documents)

def add_knowledge_file(file_path: str):

    path = Path(file_path)

    if path.suffix.lower() not in [".txt", ".pdf"]:
        return "Only PDF and TXT files are supported."

    documents, ids = load_documents()

    if path.name not in ids:
        return "File could not be indexed."

    collection.upsert(
        documents=[documents[ids.index(path.name)]],
        ids=[path.name]
    )

    return f"{path.name} uploaded and indexed successfully."