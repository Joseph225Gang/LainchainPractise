from langchain.agents import create_agent


from langchain_ollama import OllamaEmbeddings
from langchain.tools import tool
from dotenv import load_dotenv

#遷入模型

embedding = OllamaEmbeddings(model="nomic-embed-text")


from langchain_chroma import Chroma
#向量庫
vector_store = Chroma(
   collection_name = "rag_collection",
   embedding_function = embedding,
   persist_directory="./chroma_rag_db"
)

@tool(response_format="content_and_artifact")
def retrieve_context(query: str):
    """Retrieve information to help answer a query"""
    retrieved_docs = vector_store.similarity_search(query, k=2)
    content = '\n\n'.join(
       (f"Source:{doc.metadata}\nContent:{doc.page_content}") for doc in retrieved_docs
    )
    return content, retrieved_docs    


load_dotenv()

system_prompt = """
    你可以使用信息檢索工具，回答用戶的問題。
"""

agent = create_agent(
       model="deepseek:deepseek-chat",
       tools=[retrieve_context],
       system_prompt=system_prompt
)

print(agent)
#langgraph.graph.state.CompiledStateGraph
# Graph: nodes - edges 網狀

print (agent.nodes)

## pregel: google 2010 發布的技術

results = agent.invoke({"message":[{"role":"user","content":"What is the weather in SF"}]})
print (results)

messages = results["messages"]
print (f"歷史消息:{len(messages)} 條")
for message in messages:
    message.pretty_print()