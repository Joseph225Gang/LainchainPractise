from langchain_ollama import OllamaEmbeddings

embedding = OllamaEmbeddings(model="nomic-embed-text")

from langchain_chroma import Chroma
vector_store = Chroma(
   collection_name = "example_collection",
   embedding_function = embedding,
   persist_directory="./chroma_langchain_db"
)

#相似度查詢
results = vector_store.similarity_search(
   "What imitations does force-aware have?"
 )

for index, result in enumerate(results):
    print (index)
    print (result.page_content[:100])



#帶分數的相似度查詢
results = vector_store.similarity_search_with_score(
   "What imitations does force-aware have?"
 )

for doc,score in results:        #unpacking
    print (score)
    print (doc.page_content[:100])


# 用向量進行相似度查詢
vector = embedding.embed_query(
   "What imitations does force-aware have?"
)

results = vector_store.similarity_search_by_vector(
   vector
 )

print("用檢索器進行相似度查詢")
for index, result in enumerate(results):
    print (index)
    print (result.page_content[:100])

#chain: langchain: 大模型, 提示慈模板, toots, output, Runnable

from typing import List

from langchain_core.documents import Document
from langchain_core.runnables import chain

@chain
def retriever(query: str) -> List[Document]:
    return vector_store.similarity_search(query, k=1)


results = retriever.invoke("What imitations does force-aware have?")

for index, result in enumerate(results):
    print (index)
    print (result.page_content[:100])

