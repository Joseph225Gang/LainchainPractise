from langchain.agents import create_agent


from dotenv import load_dotenv
load_dotenv()

agent = create_agent(
       model="deepseek:deepseek-chat"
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