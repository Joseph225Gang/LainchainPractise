from langchain.agents import create_agent


from dotenv import load_dotenv
load_dotenv()

def get_weather(city: str) -> str:
    """Get weather for a given city"""
    return f"It's always sunny in {city}!"

agent = create_agent(
       model="deepseek:deepseek-chat",
       tools=[get_weather]
)

print(agent)

print (agent.nodes)


results = agent.invoke({"message":[{"role":"user","content":"What is the weather in SF"}]})
print (results)

messages = results["messages"]
print (f"歷史消息:{len(messages)} 條")
for message in messages:
    message.pretty_print()