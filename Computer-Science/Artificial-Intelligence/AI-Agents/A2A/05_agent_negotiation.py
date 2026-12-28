
"""
实验五:Agent 间协商

Agent 2 发起提案
    |
    v
Agent 1 评估提案
    |
    v
接受 / 拒绝 / 提出反提案
"""

from hello_agents.protocols import A2AServer, A2AClient

import threading
import time
import re
import json


# ==================================================
# 1. 创建 Agent 1：负责评估提案
# ==================================================

agent1 = A2AServer(
    name="agent1",
    description="负责评估和接受协商提案"
)


@agent1.skill("propose")
def handle_proposal(text: str) -> str:

    """处理协商提案"""

    # 提取 JSON 提案
    match = re.search(
        r'propose\s+(.+)',
        text,
        re.IGNORECASE
    )

    proposal_str = match.group(1).strip() if match else text

    try:

        proposal = json.loads(proposal_str)

        task = proposal.get("task")
        deadline = proposal.get("deadline")

        if not isinstance(deadline, int) or isinstance(deadline, bool):
            raise ValueError("deadline 必须是整数")

        if not isinstance(task, str) or not task.strip():
            raise ValueError("task 不能为空")

        # 评估提案
        if deadline >= 7:

            result = {
                "accepted": True,
                "message": "接受提案",
                "task": task,
                "deadline": deadline
            }

        else:

            result = {
                "accepted": False,
                "message": "时间太紧",
                "counter_proposal": {
                    "deadline": 7
                }
            }

        return json.dumps(result, ensure_ascii=False)

    except (ValueError, TypeError, json.JSONDecodeError) as e:

        return json.dumps({
            "accepted": False,
            "message": f"无效的提案格式：{e}"
        }, ensure_ascii=False)


# ==================================================
# 2. 创建 Agent 2：负责发起协商
# ==================================================

agent2 = A2AServer(
    name="agent2",
    description="负责发起任务协商"
)


@agent2.skill("negotiate")
def negotiate_task(text: str) -> str:

    """发起协商并联系 Agent 1"""

    # 解析任务和截止日期
    match = re.search(
        r'negotiate\s+task:(.+?)\s+deadline:(\d+)',
        text,
        re.IGNORECASE
    )

    if not match:

        return json.dumps({
            "status": "error",
            "message": "无效的协商请求"
        }, ensure_ascii=False)

    task = match.group(1).strip()

    deadline = int(match.group(2))

    # 创建提案
    proposal = {
        "task": task,
        "deadline": deadline
    }

    print("\nAgent 2 发起提案：")
    print(proposal)

    # ==================================================
    # 3. Agent 2 通过 A2A Client 联系 Agent 1
    # ==================================================

    client = A2AClient(
        "http://localhost:7000"
    )

    response = client.execute_skill(
        "propose",
        "propose " + json.dumps(
            proposal,
            ensure_ascii=False
        )
    )

    # 获取 Agent 1 的评估结果
    evaluation = response.get("result", "")

    print("\nAgent 1 的评估结果：")
    print(evaluation)

    # 返回协商结果
    return json.dumps({
        "status": "completed",
        "proposal": proposal,
        "evaluation": evaluation
    }, ensure_ascii=False)


# ==================================================
# 4. 启动两个 Agent 服务
# ==================================================

def start_agent1():

    agent1.run(
        host="localhost",
        port=7000
    )


def start_agent2():

    agent2.run(
        host="localhost",
        port=7001
    )


if __name__ == "__main__":

    threading.Thread(
        target=start_agent1,
        daemon=True
    ).start()

    threading.Thread(
        target=start_agent2,
        daemon=True
    ).start()

    # 等待服务启动
    time.sleep(2)

    print("Agent 1 和 Agent 2 已启动")


    # ==================================================
    # 5. 创建客户端并发送协商请求
    # ==================================================

    client = A2AClient(
        "http://localhost:7001"
    )

    response = client.execute_skill(
        "negotiate",
        "negotiate task:完成项目开发 deadline:5"
    )

    print("\n最终协商结果:")
    print("=" * 60)
    print(response.get("result"))
    print("=" * 60)

    # 保持服务运行
    try:

        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        print("\n协商服务已停止")
