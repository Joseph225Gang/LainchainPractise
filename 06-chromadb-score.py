
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# Embedding Model
embedding = OllamaEmbeddings(model="qwen3-embedding:4b")

# Distance Metrics
score_measures = [
    "default",
    "cosine",
    "l2",
    "ip"
]

# Create four ChromaDB Collections
persist_dir = "./chromadb_score_db"
vector_stores = []

for score_measure in score_measures:

    collection_name = f"my_collection_{score_measure}"

    if score_measure == "default":
        collection_metadata = None
    else:
        collection_metadata = {"hnsw:space": score_measure}

    vector_store = Chroma(
        collection_name=collection_name,
        embedding_function=embedding,
        persist_directory=persist_dir,
        collection_metadata=collection_metadata
    )

    vector_stores.append(vector_store)

print("Number of Vector Stores:", len(vector_stores))


# Indexing
def indexing(docs):

    print("\n加入文檔:")

    for vector_store in vector_stores:

        ids = vector_store.add_documents(docs)

        print(f"\n集合: {vector_store._collection.name}")
        print(ids)


# Query with Score
def query_with_score(query):

    for i, vector_store in enumerate(vector_stores):

        results = vector_store.similarity_search_with_score(query)

        print(f"\n搜索: {query}")
        print(f"Collection: {score_measures[i]}")

        for doc, score in results:

            print(doc.page_content, end=' ')
            print(f"Score: {score}")


# Documents
#docs = [
#    Document(page_content="這個小米手機很好用"),
#    Document(page_content="我國宜蘭盛產小米")
#]

# Indexing
#indexing(docs)

# Searching
query_with_score("what's your name")
