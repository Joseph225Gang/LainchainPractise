from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


from dotenv import load_dotenv
load_dotenv()

checkpointer = InMemorySaver()

agent = create_agent(
       model="deepseek:deepseek-chat",
       checkpointer = checkpointer
)

print(agent)
#langgraph.graph.state.CompiledStateGraph
# Graph: nodes - edges 網狀

print (agent.nodes)

## pregel: google 2010 發布的技術

config = {"configurable": {"thread_id":"1"}}


#第一輪通話
#問

results = agent.invoke({"message":[{"role":"user","content":"What is the weather in SF"}]},
                        config=config)
print (results)
#答


#第二輪通話
#問

results = agent.invoke({"message":{"role":"user","content":"來一首宋詞"}},
                       config=config)
print (results)
#答
messages = results["messages"]
print (f"歷史消息:{len(messages)} 條")
for message in messages:
    message.pretty_print()