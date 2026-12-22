from app.ingestion.loader import Document as RawDocument, load_document
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunker(docs: RawDocument | list[RawDocument]) -> list[Document]:
    # Normalize single Document into a list so both inputs work
    if isinstance(docs, RawDocument):
        docs = [docs]

    # Convert custom documents to LangChain Documents
    lc_docs = [
        Document(
            page_content=d.content, metadata={"title": d.title, "source": d.url}
        )
        for d in docs
    ]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    # split_documents() preserves {"title", "source"} on every chunk
    chunks = splitter.split_documents(lc_docs)

    # Add chunk_index directly to each LangChain Document's metadata
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_index"] = i

    return chunks


# Test
if __name__ == "__main__":
    test_url = "https://fastapi.tiangolo.com/tutorial/"

    document = load_document(test_url)
    chunks = chunker(document)

    print(type(chunks))  
    print(type(chunks[1])) 
    print(chunks[1].metadata)  
    print(chunks[1].page_content)
