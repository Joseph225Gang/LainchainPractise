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


for event in agent.stream({"message":[{"role":"user","content":"What is the weather in SF"}]},
                       stream_mode="values" #消息
):
    
 messages = event["messages"]
print (f"歷史消息:{len(messages)} 條")
messages[-1].pretty_print()


for chunk in agent.stream({"message":[{"role":"user","content":"What is the weather in SF"}]},
                       stream_mode="values" #消息
):
    
  print(chunk[0].content, end=' ')