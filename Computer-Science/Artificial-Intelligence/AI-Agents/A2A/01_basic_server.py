
"""
实验一：创建 A2A Agent 服务端
"""

from hello_agents.protocols import A2AServer

import threading
import time
import re


# ==================================================
# 1. 创建研究员 Agent 服务
# ==================================================

researcher = A2AServer(
    name="researcher",
    description="负责搜索和分析资料的Agent",
    version="1.0.0"
)


# ==================================================
# 2. 定义 research 技能
# ==================================================

@researcher.skill("research")
def handle_research(text: str) -> str:

    """处理研究请求"""

    # 提取研究主题
    match = re.search(
        r'research\s+(.+)',
        text,
        re.IGNORECASE
    )

    topic = match.group(1).strip() if match else text

    # 模拟研究过程
    result = {
        "topic": topic,
        "findings": f"关于{topic}的研究结果...",
        "sources": [
            "来源1",
            "来源2",
            "来源3"
        ]
    }

    return str(result)


# ==================================================
# 3. 启动服务
# ==================================================

def start_server():

    researcher.run(
        host="localhost",
        port=5000
    )


if __name__ == "__main__":

    server_thread = threading.Thread(
        target=start_server,
        daemon=True
    )

    server_thread.start()

    print("研究员Agent服务已启动")
    print("地址:http://localhost:5000")

    # 保持程序运行
    try:

        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        print("\n服务已停止")
