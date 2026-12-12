from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model=init_chat_model(
   model="deepseek:depseek-chat",
   temperature=0.1
)

import requests, pathlib

url = "https://storage.googleapis.com/benchmarks-artifacts/chinook/Chinook"
local_path = pathlib.Path("Chinook.db")

if local_path.exists():
    print(f"{local_path} already exists, skiping download.")
else:
    response = requests.get(url)
    if response.status_code == 200:
       local_path.write_bytes(response.content)
       print(f"File downloaded and saved as {local_path}")
    else:
       print(f"Failed to download the file. Status code: {response.status}")

from langchain_community.utilities import SQLDatabase

db = SQLDatabase.from_uri("sqlite:///Chinook.db") # sqlite

print(f"資料庫: {db.dialect}")
print(f"資料庫: {db.get_usable_table_names()}")
print(f'藝術家(Artist)示例: {db.run("SELECT * FROM Artist LIMIT 5;")}')

from langchain_community.agent_toolkits import SQLDatabaseToolkit

toolkit = SQLDatabaseToolkit(db=db, llm=model)

tools = toolkit.get_tools()
for tool in tools:
    print(f"可用工具: {tool.name}: {tool.description}\n")

system_prompt = """
您是一個用於與SQL資料庫交互的智能體。
給定一個輸入問題，首先創建一個語法正確的{dialect}查詢語句，
然後查看查詢結果並返回答案。除非用戶明確指定他們希望獲取的具體示例數量，
否則始終將查詢結果限制在最多{top_k}條。

您可以通過相關例對結果進行排序，已返回資料庫中最有意義的示例。
永遠不要查詢特定表的所有列， 只詢問與問題相關的例。

在執行查詢之前， 您必須仔細檢查查詢語句。如果在執行查詢時出現錯誤，
請重新編寫查詢並重試。

不要對資料庫執行任何DML語句(INSERT，UPDATE，DELETE，DROP等)。
開始時，您應該始終先查看資料庫中的表，以了解可以查詢什們。 不要跳過此步驟。

然後您應該查詢最相關表的模式結構。
""".format(
      dialect=db.dialect,
      top_k=5,
)

from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.checkpoint.memory import InMemorySaver

agent = create_agent(
      model,
      tools,
      system_prompt=system_prompt,
      middleware=[
          HumanInTheLoopMiddleware(
             interrupt_on={"sql_db_query": True},
             description_prefix="Tool execution pending approval",
         ),
      ],
      checkpointer=InMemorySaver(),
)

question = "哪個流派的曲目頻軍長度最長?"
config = {"configurable": {"thread_id": "1"}}

decision = [{"type": "reject"}]

for step in agent.stream(
    {"messages": [{"role": "user", "content": question}]},
    stream_mode="values",
):

    if "message" in step:
        step["message"][-1].pretty_print()
    if "__interrupt__" in step:
         print("INTERRUPTED:")
         interrupt = step["__interrupt__"][0]
         for request in interrupt.value["action_requests"]:
             print(request["description"])
    user_input = input("\n請輸日您的決定 (approve/reject/edit): ").strip().lower()
    if user_input == "approve":
           decisions = [{"type": "approve"}]
    elif user_input == "reject":
            decisions = [{"type": "reject"}]
    elif user_input == "edit":
            decisions = [{"type": "edit"}]
    else:
            print("無效輸入 默認批准")
            decisions = [{"type": ""}]
else:
        pass

from langgraph.types import Command

for step in agent.stream(
      Command(resume={"decisions": decisions}),
      config,
      stream_mode="values",
  ):
      if "messages" in step:
           step["messages"][-1].pretty_print()
      elif "__interrupt__" in step:
           print("INTERRUPTED:")
           interrupt = step["__interrupt__"][0]
           for request in interrupt.value["action_requests"]:
               print(request["decription"])
else:
    pass