
"""
实验四:A2A 智能客服系统

接待员 Agent
    |
    |-- 技术专家 Agent
    |
    |-- 销售顾问 Agent
"""

from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import A2ATool
from hello_agents.protocols import A2AServer

from dotenv import load_dotenv

import threading
import time
import re


# ==================================================
# 1. 加载环境变量
# ==================================================

load_dotenv()

llm = HelloAgentsLLM()


# ==================================================
# 2. 创建技术专家 Agent 服务
# ==================================================

tech_expert = A2AServer(
    name="tech_expert",
    description="技术专家，回答技术问题"
)


@tech_expert.skill("answer")
def answer_tech_question(text: str) -> str:

    match = re.search(
        r'answer\s+(.+)',
        text,
        re.IGNORECASE
    )

    question = match.group(1).strip() if match else text

    return (
        f"技术回答：关于'{question}',"
        "我建议您查看我们的技术文档..."
    )


# ==================================================
# 3. 创建销售顾问 Agent 服务
# ==================================================

sales_advisor = A2AServer(
    name="sales_advisor",
    description="销售顾问，回答销售问题"
)


@sales_advisor.skill("answer")
def answer_sales_question(text: str) -> str:

    match = re.search(
        r'answer\s+(.+)',
        text,
        re.IGNORECASE
    )

    question = match.group(1).strip() if match else text

    return (
        f"销售回答：关于'{question}',"
        "我们有特别优惠..."
    )


# ==================================================
# 4. 启动两个专家服务
# ==================================================

def start_tech_server():

    tech_expert.run(
        host="localhost",
        port=6000
    )


def start_sales_server():

    sales_advisor.run(
        host="localhost",
        port=6001
    )


threading.Thread(
    target=start_tech_server,
    daemon=True
).start()

threading.Thread(
    target=start_sales_server,
    daemon=True
).start()


# 等待服务启动
time.sleep(2)

print("技术专家和销售顾问服务已启动")


# ==================================================
# 5. 创建接待员 Agent
# ==================================================

receptionist = SimpleAgent(
    name="接待员",

    llm=llm,

    system_prompt="""
你是一个专业的客服接待员。

你的任务：

1. 分析客户的问题类型。

2. 如果是技术问题，调用 tech_expert 工具。

3. 如果是价格、购买或优惠问题，
   调用 sales_advisor 工具。

4. 获取专家的回答。

5. 整理专家的回答并返回给客户。

请保持礼貌和专业。

不要编造专家没有提供的信息。
"""
)


# ==================================================
# 6. 添加技术专家 A2A 工具
# ==================================================

tech_tool = A2ATool(
    agent_url="http://localhost:6000",

    name="tech_expert",

    description="技术专家，回答技术相关问题"
)

receptionist.add_tool(tech_tool)


# ==================================================
# 7. 添加销售顾问 A2A 工具
# ==================================================

sales_tool = A2ATool(
    agent_url="http://localhost:6001",

    name="sales_advisor",

    description="销售顾问，回答价格、购买相关问题"
)

receptionist.add_tool(sales_tool)


# ==================================================
# 8. 处理客户咨询
# ==================================================

def handle_customer_query(query):

    print("\n客户咨询:", query)

    print("=" * 50)

    # 接待员自动判断是否调用专家
    response = receptionist.run(query)

    print("\n客服回复:")
    print(response)

    print("=" * 50)


# ==================================================
# 9. 测试不同类型的问题
# ==================================================

if __name__ == "__main__":

    handle_customer_query(
        "你们的 API 如何调用？"
    )

    handle_customer_query(
        "企业版的价格是多少？"
    )

    handle_customer_query(
        "如何集成到我的 Python 项目中？"
    )

    # 保持服务运行
    try:

        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        print("\n客服系统已停止")
