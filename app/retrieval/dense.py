from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore

def search(question, k=5):
    store = QdrantVectorStore.from_existing_collection(
        embedding=HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5"),
        url="http://localhost:6333",
        collection_name="devdocs_rag",
    )
    return store.similarity_search(question, k=k)

if __name__ == "__main__":
    for doc in search("How do I declare a path parameter?"):
        print(doc.metadata.get("source"))
        print(doc.page_content[:300])
        print("---")