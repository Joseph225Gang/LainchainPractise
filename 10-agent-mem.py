from langchain.agents import create_agent


from dotenv import load_dotenv
load_dotenv()

his_messages = []

agent = create_agent(
       model="deepseek:deepseek-chat"
)

print(agent)
#langgraph.graph.state.CompiledStateGraph
# Graph: nodes - edges 網狀

print (agent.nodes)

## pregel: google 2010 發布的技術

#第一輪通話
#問

results = agent.invoke({"message":[{"role":"user","content":"What is the weather in SF"}]})
print (results)
#答
messages = results["messages"]
his_messages = messages

#第二輪通話
#問
message = {"role":"user","content":"來一首宋詞"}
his_messages.append(message)
results = agent.invoke({"message":his_messages})
print (results)
#答
messages = results["messages"]
print (f"歷史消息:{len(messages)} 條")
for message in messages:
    message.pretty_print()