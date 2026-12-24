from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from app.ingestion.chunker import chunker, load_document

def embeddings(chunks):
    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")

    vector_store = QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        url="http://localhost:6333",
        collection_name="devdocs_rag",
        force_recreate= True,
    )


if __name__ == "__main__":
    test_url = "https://fastapi.tiangolo.com/tutorial/"

    document = load_document(test_url)
    chunks = chunker(document)
    vector_store = embeddings(chunks)
    print("Successfully indexed chunks:", len(chunks))