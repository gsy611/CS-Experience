
"""
实验三：在 SimpleAgent 中使用 A2ATool
"""

from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import A2ATool

from dotenv import load_dotenv


# ==================================================
# 1. 加载环境变量
# ==================================================

load_dotenv()

llm = HelloAgentsLLM()


# ==================================================
# 2. 创建协调者 Agent
# ==================================================

coordinator = SimpleAgent(
    name="协调者",
    llm=llm,

    system_prompt="""
你是一个协调者 Agent。

你的任务是根据用户的问题，
判断是否需要让研究员 Agent 帮忙研究。

如果需要研究资料，
请调用 researcher 工具。

最后整理研究结果并回答用户。
"""
)


# ==================================================
# 3. 创建 A2A 工具
# ==================================================

researcher_tool = A2ATool(
    name="researcher",

    description="研究员Agent,可以搜索和分析资料",

    agent_url="http://localhost:5000"
)


# ==================================================
# 4. 将 A2A 工具添加到协调者
# ==================================================

coordinator.add_tool(researcher_tool)


# ==================================================
# 5. 执行任务
# ==================================================

response = coordinator.run(
    "请让研究员帮我研究AI在教育领域的应用"
)

print("\n协调者的回答:")
print(response)
