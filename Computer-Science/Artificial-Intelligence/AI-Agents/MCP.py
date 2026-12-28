"""
多 Agent 协作的智能文档助手

Agent 1: GitHub 搜索专家
    使用 GitHub MCP Server 搜索 GitHub 仓库。

Agent 2: 文档生成专家
    根据搜索结果生成 Markdown 研究报告。

最后使用 Python 将报告保存为 report.md。
"""

import os
import traceback

from dotenv import load_dotenv
from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import MCPTool


# ============================================================
# 1. 加载环境变量
# ============================================================

load_dotenv(dotenv_path="../HelloAgents/.env")

print("=" * 70)
print("多 Agent 协作的智能文档助手")
print("=" * 70)


# ============================================================
# 2. 创建 Agent 1：GitHub 搜索专家
# ============================================================

print("\n【步骤1】创建 GitHub 搜索专家...")

github_searcher = SimpleAgent(
    name="GitHub搜索专家",

    llm=HelloAgentsLLM(),

    system_prompt="""
你是一个 GitHub 搜索专家。

你的任务是搜索 GitHub 仓库并返回结果。

请返回清晰、结构化的搜索结果，包括：
- 仓库名称
- 简短描述

保持简洁，不要添加额外的解释。
"""
)

# 创建 GitHub MCP 工具
github_tool = MCPTool(
    name="gh",
    description="搜索和访问 GitHub 仓库",
    server_command=[
        "npx",
        "-y",
        "@modelcontextprotocol/server-github"
    ]
)

# 将 MCP 工具添加到 Agent
github_searcher.add_tool(github_tool)


# ============================================================
# 3. 创建 Agent 2：文档生成专家
# ============================================================

print("\n【步骤2】创建文档生成专家...")

document_writer = SimpleAgent(
    name="文档生成专家",

    llm=HelloAgentsLLM(),

    system_prompt="""
你是一个文档生成专家。

你的任务是根据提供的信息生成结构化的 Markdown 报告。

报告应该包括：

1. 标题
2. 简介
3. 主要内容（分点列出，包括项目名称、描述等）
4. 总结

请直接输出完整的 Markdown 格式报告内容。
不要使用工具保存文件。
"""
)

# 创建文件系统 MCP 工具
fs_tool = MCPTool(
    name="fs",
    description="访问本地文件系统",
    server_command=[
        "npx",
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "."
    ]
)

# 将文件系统工具添加到 Agent
document_writer.add_tool(fs_tool)


# ============================================================
# 4. 执行任务：Agent 1 搜索 GitHub
# ============================================================

try:

    print("\n" + "=" * 70)
    print("开始执行任务...")
    print("=" * 70)

    print("\n【步骤3】Agent1 搜索 GitHub...")

    search_task = """
搜索关于 'AI agent' 的 GitHub 仓库，
返回前 5 个最相关的结果。
"""

    # Agent 自动判断并调用 GitHub MCP 工具
    search_results = github_searcher.run(search_task)

    print("\nGitHub 搜索结果：")
    print("-" * 70)
    print(search_results)
    print("-" * 70)


    # ========================================================
    # 5. 执行任务：Agent 2 生成 Markdown 报告
    # ========================================================

    print("\n【步骤4】Agent2 生成报告...")

    report_task = f"""
根据以下 GitHub 搜索结果，
生成一份 Markdown 格式的研究报告：

{search_results}

报告要求：

1. 标题：# AI Agent框架研究报告

2. 简介：
说明这是关于 AI Agent 的 GitHub 项目调研。

3. 主要发现：
列出找到的项目及其特点，
包括项目名称、描述等。

4. 总结：
总结这些项目的共同特点。

请直接输出完整的 Markdown 格式报告。
"""

    # Agent 根据搜索结果生成报告
    report_content = document_writer.run(report_task)

    print("\n报告内容:")
    print("=" * 70)
    print(report_content)
    print("=" * 70)


    # ========================================================
    # 6. 保存 Markdown 报告
    # ========================================================

    print("\n【步骤5】保存报告到文件...")

    try:

        with open(
            "report.md",
            "w",
            encoding="utf-8"
        ) as f:

            f.write(report_content)

        print("报告已保存到 report.md")

        # 验证文件是否成功保存
        file_size = os.path.getsize("report.md")

        print(f"文件大小：{file_size} 字节")

    except Exception as e:

        print(f"保存失败：{e}")


    # ========================================================
    # 7. 任务完成
    # ========================================================

    print("\n" + "=" * 70)
    print("任务完成！")
    print("=" * 70)


except Exception as e:

    print(f"\n执行过程中发生错误:{e}")

    traceback.print_exc()
