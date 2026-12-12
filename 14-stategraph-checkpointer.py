## checkpointer: 檢查點管理氣，存儲
## checkpoint: 檢查點，狀態圖的總體況太快照
## thread_id 管理
## 作用: 記憶管理，時間旅行(time travel)，pause(human-in-the-loop)，容錯

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver #checkpointer

from langchain_core.runnables import RunnableConfig
from typing import Annotated
from typing_extensions import TypedDict
from operator import add

# 表達狀態: 是整個狀態圖的狀態
class State(TypedDict):
      foo: str
      bar: Annotated[list[str], add]

def node_a(state: State):
    return {"foo": "a", "bar": ["a"]}

def node_b(state: State):
    return {"foo": "b", "bar": ["b"]}

# 構建狀態圖
workflow = StateGraph(State)
workflow.add_node(node_a)
workflow.add_node(node_b)
workflow.add_edge(START, "node_a")
workflow.add_edge("node_a", "node_b")
workflow.add_edge("node_b", END)

# 檢查點管理器:
checkpointer = InMemorySaver()

#編譯
graph = workflow.compile(checkpointer=checkpointer)

#配置
config: RunnableConfig = {
     "configurable":{"thread_id": "1"}
}

#調用
results = graph.invoke({"foo":""}, config)
print(results)

## 狀態查看
print(graph.get_state(config))

for checkpoint_tuple in checkpointer.list(config):
    print()
    print(checkpoint_tuple)
    print(checkpoint_tuple[2]["step"])
    print(checkpoint_tuple[2]["source"])
    print(checkpoint_tuple[1]["channel_values"])