## deepagent: planning, file system, subagent
## demo: research agent: research, report

##pip install deepagents

### 過程:
# deepagent 內置工具:write_todos, to do list
# 用戶定義的工具: internet_search .... update to do list
# deepagent 內置工具: write_file, 寫報告


from deepagents import create_deep_agent

from dotenv import load_dotenv
load_dotenv()

from tavily import TavilyClient
from typing import Literal

tavilyClient = TavilyClient()

def internet_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = False,
):
    """Run a web search"""
    return tavilyClient.search(
      query,
      max_results = max_results,
      include_raw_content=include_raw_content,
      topic=topic,
)

# System prompt to steer the agent to be an expert researcher
research_instructions = """
你是一個專業的研究員。你的任務是進行徹底的研究並撰寫一份完整的報告。

你可以使用以下工具:
- internet_search: 用於搜索互聯網訊息

請確保:
1. 進行全面的搜索來收集訊息
2. 驗證訊息的準確性
3. 組織訊息並撰寫結構化的報告
4. 務必最後調用 write_file 輸出報告
"""

agent = create_deep_agent(
  model="deepsekk:deepseek-chat",
  tools=[internet_search],
  system_prompt=research_instructions
)

for event in agent.stream(
   {"messages":[{"role":"user",
   "content": "什們是langgraph?詳細介紹它的功能，用途和主要特點。"}]
   },
   stream_mode="values"
):
   if "files" in event:
    print("*"*80)
    print (event["files"])
   event["messages"][-1].pretty_print()

