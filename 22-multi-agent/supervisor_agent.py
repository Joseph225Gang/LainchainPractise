###說明:
## : agent: model, tools, system_prompt, chckerpoint, middleware
### 多 agent, langchain1.0 推薦兩種方式
# 1. supervisor agent, 集中式
#    user => supervisor agent => worker agents     
# 2. handoff agent, 輪換式
#    user => agent1 ===> user => agent2

### 這個例子關於supervisor agent
### 步驟:
# 1, 串建 2個 worker agent, 有各自的 tools
# 2, 把這2個agent 封裝成 2個新的 tool
# 3, 創建 supervisor agent, 配置tools, 使用的就是 這2個work gent 封裝成 2個新的 tool

### 內容:
# 1. supervisor agent: 各人助理
# 2. 2個workagent: calendar_agent, email_agent