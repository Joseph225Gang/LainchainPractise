from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool, ToolRuntime

from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.types import Command

from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()

SYSTEM_PROMPT = """You are an expert weather forecaster, who speaks, who speaks in puns

you have access to two tools:

- get_weather_for_location: use this to get the weather for a specific location
-get_user_location: use this to get the user's location

If a user asks you for the weather, make sure you know the locatoin. If you can tell

用中文回答
"""

@tool
def get_weather_for_location(city:str) -> str:
   """Get weather for a given city."""
   return f"It's always sunny in {city}!"

@dataclass
class Context:
      """Custom runtime context schema."""
      user_id:str
@tool
def get_user_location(runtime: ToolRuntime[Context]) -> str:
    """Retrieve user information based on user ID."""
    user_id = runtime.context.user_id
    return "Florida" if user_id == "1" else "SF"

@dataclass
class ResponseFormat:
     """Response schema for the agent."""
     punny_response: str
     weather_conditions: str | None = None

checkpointer = InMemorySaver()

agent = create_agent(
   model="deepseek:deepseek-chat",
   system_prompt=SYSTEM_PROMPT,
   tools=[get_user_location, get_weather_for_location],
   middleware=[
        HumanInTheLoopMiddleware(
               interrupt_on={
                   "get_user_location": True,
                   "get_weather_for_location": {
                        "allowed_decisions": ["approve", "reject"]
                 }
             },
             description_prefix="工具執行掛起等待決策: "
           )
      ],
   context_schema=Context,
   response_format=ResponseFormat,
   checkpointer=checkpointer
)

config = {"configurable":{"thread_id": "1"}}

response = agent.invoke(
    {"message": [{"role": "user", "content": "what is the weather outside?"}]},
    config=config,
    context=Context(user_id="1")
)

print(response['structured_response'])

if "__interrupt__" in response:
    print("INTERRUPTED")
    interrupt = response["__interrupt__"][0]
    for request in interrupt.value["action_requests"]:
        print(request["description"])

#第2個指令
response = agent.invoke(
    Command(
        resume={"decisions": [
           {"type": "approve"}
        ]},
     ),
    config=config,
    context=Context(user_id="1")
)


if "__interrupt__" in response:
    print("INTERRUPTED")
    interrupt = response["__interrupt__"][0]
    for request in interrupt.value["action_requests"]:
        print(request["description"])
