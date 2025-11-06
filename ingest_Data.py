from pinecone import Pinecone
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_text_splitters import MarkdownHeaderTextSplitter

from langchain_core.documents import Document
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders import UnstructuredMarkdownLoader

from metadata import metadata

from langchain_huggingface import HuggingFaceEmbeddings

from dotenv import load_dotenv
import os

#initialize
load_dotenv()

os.environ["HF_HUB_DISABLE_SSL_VERIFY"] = "True"

model_name = "sentence-transformers/all-MiniLM-L6-v2"
embeddings = HuggingFaceEmbeddings(model_name=model_name)

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = "charly0ira0documents"

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(INDEX_NAME)

headers_to_split_on = [
    ("#", "Title"),
    ("##", "Subtitle"),
    ("###", "Division"),
]

doc_path = "./Document Control Manager/Gate 0/Project Charter Document Control Manager DCM V02 - signed.md"

with open(doc_path, "r", encoding="utf-8") as f:
    markdown_text = f.read()

text_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)

#load data
data = text_splitter.split_text(markdown_text)

for i, chunk in enumerate(data):
    chunk.metadata.update(metadata)
    chunk.metadata["source"] = doc_path

data
print(data)
print()

for chunks in data:
    print()
    print(type(chunks))
    print(chunks)

#get vectors
text_chunks = [chunk.page_content for chunk in data]
vectores = embeddings.embed_documents(text_chunks)

print()
print(vectores)

#prepare data for pinecone
docs_for_pinecone = []

for i, chunk in enumerate(data):
    clean_metadata = {key: str(value) for key, value in chunk.metadata.items()}
    clean_metadata["text"] = chunk.page_content

    document_upsert = {
        "id": f"{doc_path}_chunk_{i}",
        "values": vectores[i],
        "metadata": clean_metadata
    }
    docs_for_pinecone.append(document_upsert)

#upsert docs to pinecone
NAMESPACE = "Gate 0"

batch_size = 100
for i in range(0, len(docs_for_pinecone), batch_size):
    lote = docs_for_pinecone[i:i + batch_size]
    print(f"Subiendo lote {int(i/batch_size) + 1}...")
    index.upsert(vectors=lote, namespace=NAMESPACE)

print("¡Subida completada!")