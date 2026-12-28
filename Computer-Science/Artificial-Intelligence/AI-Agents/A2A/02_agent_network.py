
"""
实验二：创建多个 Agent 组成的 A2A 网络

Researcher -> Writer -> Editor
"""

from hello_agents.protocols import A2AServer, A2AClient

import threading
import time
import re
import ast


# ==================================================
# 1. 创建 Researcher Agent
# ==================================================

researcher = A2AServer(
    name="researcher",
    description="研究员"
)


@researcher.skill("research")
def do_research(text: str) -> str:

    match = re.search(
        r'research\s+(.+)',
        text,
        re.IGNORECASE
    )

    topic = match.group(1).strip() if match else text

    result = {
        "topic": topic,
        "findings": f"{topic}的研究结果"
    }

    return str(result)


# ==================================================
# 2. 创建 Writer Agent
# ==================================================

writer = A2AServer(
    name="writer",
    description="撰写员"
)


@writer.skill("write")
def write_article(text: str) -> str:

    match = re.search(
        r'write\s+(.+)',
        text,
        re.IGNORECASE
    )

    content = match.group(1).strip() if match else text

    # 解析 Researcher 返回的字典字符串
    try:

        data = ast.literal_eval(content)

        topic = data.get("topic", "未知主题")
        findings = data.get("findings", "无研究结果")

    except (ValueError, SyntaxError):

        topic = "未知主题"
        findings = content

    article = f"""
# {topic}

## 研究结果

{findings}

## 文章内容

本文介绍了{topic}的相关研究。
"""

    return article


# ==================================================
# 3. 创建 Editor Agent
# ==================================================

editor = A2AServer(
    name="editor",
    description="编辑"
)


@editor.skill("edit")
def edit_article(text: str) -> str:

    match = re.search(
        r'edit\s+(.+)',
        text,
        re.IGNORECASE
    )

    article = match.group(1).strip() if match else text

    result = {
        "article": article + "\n\n[已编辑优化]",
        "feedback": "文章质量良好",
        "approved": True
    }

    return str(result)


# ==================================================
# 4. 启动三个 Agent 服务
# ==================================================

def start_researcher():
    researcher.run(host="localhost", port=5000)


def start_writer():
    writer.run(host="localhost", port=5001)


def start_editor():
    editor.run(host="localhost", port=5002)


if __name__ == "__main__":

    threading.Thread(
        target=start_researcher,
        daemon=True
    ).start()

    threading.Thread(
        target=start_writer,
        daemon=True
    ).start()

    threading.Thread(
        target=start_editor,
        daemon=True
    ).start()

    # 等待服务启动
    time.sleep(2)

    print("三个 Agent 服务已启动")


    # ==================================================
    # 5. 创建客户端
    # ==================================================

    researcher_client = A2AClient(
        "http://localhost:5000"
    )

    writer_client = A2AClient(
        "http://localhost:5001"
    )

    editor_client = A2AClient(
        "http://localhost:5002"
    )


    # ==================================================
    # 6. 定义协作流程
    # ==================================================

    def create_content(topic):

        # 第一步：Researcher 研究
        print("\n【步骤1】Researcher 开始研究...")

        research = researcher_client.execute_skill(
            "research",
            f"research {topic}"
        )

        research_data = research.get("result", "")

        print("研究结果：")
        print(research_data)


        # 第二步：Writer 撰写
        print("\n【步骤2】Writer 开始撰写...")

        article = writer_client.execute_skill(
            "write",
            f"write {research_data}"
        )

        article_content = article.get("result", "")

        print("文章内容：")
        print(article_content)


        # 第三步：Editor 编辑
        print("\n【步骤3】Editor 开始编辑...")

        final = editor_client.execute_skill(
            "edit",
            f"edit {article_content}"
        )

        final_result = final.get("result", "")

        return final_result


    # ==================================================
    # 7. 执行任务
    # ==================================================

    result = create_content(
        "AI在医疗领域的应用"
    )

    print("\n最终结果:")
    print("=" * 60)
    print(result)
    print("=" * 60)

    # 保持三个服务运行
    try:

        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        print("\n服务已停止")
