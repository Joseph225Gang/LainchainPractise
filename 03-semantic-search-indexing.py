## 索引
# 1. 讀取PDF,  按照頁來管理, Document, List[Document]
# 2. 分割文本, 文本段 (chunk),Document, List[Document]
# 3. 向量化: 文本段 <=> 向量, 需要遷入模型來輔助
# 4. 向量庫: 把多個文本段/向量存到向量庫, OK了。

# pip install pypdf

# 1. 讀取PDF,  按照頁來管理, Document, List[Document]
from langchain_community.document_loaders import PyPDFLoader

file_path = r"C:\langchain\mylangchain1.0\A_Hybrid_CNN-SVM_Algorithm_for_Detecting_Manufactu.pdf"

loader = PyPDFLoader(file_path)

docs = loader.load()

print (len(docs))
print (type(docs[0]))
print (docs[0])

# 2. 分割文本, 文本段 (chunk),Document, List[Document]
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
   chunk_size = 1000,      # char/token/chunk
   chunk_overlap = 200,
   add_start_index = True
)

all_splits = text_splitter.split_documents(docs) # List[Document]
print (len(all_splits))  #119
print (all_splits[0])

# 3. 向量化: 文本段 <=> 向量, 需要遷入模型來輔助
from langchain_ollama import OllamaEmbeddings

embedding = OllamaEmbeddings(model="nomic-embed-text")

vector_0 = embedding.embed_query(all_splits[0].page_content)
print (len(vector_0)) #768
print (vector_0)

#4.向量庫: 把多個文本段/向量存到向量庫
from langchain_chroma import Chroma
vector_store = Chroma(
   collection_name = "example_collection",
   embedding_function = embedding,
   persist_directory="./chroma_langchain_db"
)

ids = vector_store.add_documents(documents=all_splits)

print (len(ids))  #119
print (ids)