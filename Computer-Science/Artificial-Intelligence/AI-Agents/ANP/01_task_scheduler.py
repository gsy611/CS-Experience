
"""
分布式任务调度系统

使用：
1. ANPDiscovery 创建服务发现中心
2. register_service 注册计算节点
3. ANPTool 将服务发现能力添加到 Agent
4. SimpleAgent 根据任务需求选择节点
"""

from hello_agents.protocols import (
    ANPDiscovery,
    register_service
)

from hello_agents import (
    SimpleAgent,
    HelloAgentsLLM
)

from hello_agents.tools.builtin import ANPTool

from dotenv import load_dotenv

import random


# ============================================================
# 1. 加载环境变量
# ============================================================

load_dotenv()

llm = HelloAgentsLLM()


# ============================================================
# 2. 创建服务发现中心
# ============================================================

discovery = ANPDiscovery()


# ============================================================
# 3. 注册计算节点
# ============================================================

for i in range(10):

    # 随机生成计算节点信息
    metadata = {
        "load": round(random.uniform(0.1, 0.9), 2),

        "cpu_cores": random.choice([4, 8, 16]),

        "memory_gb": random.choice([16, 32, 64]),

        "gpu": random.choice([True, False])
    }

    # 注册服务
    register_service(
        discovery=discovery,

        service_id=f"compute_node_{i}",

        service_name=f"计算节点{i}",

        service_type="compute",

        capabilities=[
            "data_processing",
            "ml_training"
        ],

        endpoint=f"http://node{i}:8000",

        metadata=metadata
    )


# 显示注册结果
services = discovery.list_all_services()

print("=" * 60)
print("计算节点注册完成")
print("=" * 60)

print(f"总共注册了 {len(services)} 个计算节点")


# ============================================================
# 4. 创建任务调度 Agent
# ============================================================

scheduler = SimpleAgent(

    name="任务调度器",

    llm=llm,

    system_prompt="""
你是一个智能任务调度器。

你的任务是根据用户的任务需求，
从服务发现中心选择最合适的计算节点。

你需要考虑以下因素：

1. 任务是否需要 GPU。
2. CPU 核心数是否充足。
3. 内存是否充足。
4. 当前节点负载是否过高。

选择节点时：

- 深度学习训练优先选择有 GPU 的节点。
- 大规模文本处理优先选择高内存节点。
- 轻量级数据分析优先选择低负载节点。

请注意：

1. 只能选择服务发现中心中实际存在的节点。
2. 不要编造节点信息。
3. 列出可用节点及其硬件信息。
4. 说明最终选择的节点和原因。
5. 如果没有符合要求的节点，请明确说明。
"""
)


# ============================================================
# 5. 创建 ANP 工具
# ============================================================

anp_tool = ANPTool(

    name="service_discovery",

    description="""
服务发现工具。

可以查询已经注册的计算节点，
查看节点的负载、CPU、内存和 GPU 信息，
帮助调度器选择合适的计算资源。
""",

    discovery=discovery
)


# 将 ANP 工具添加到 Agent
scheduler.add_tool(anp_tool)


# ============================================================
# 6. 定义任务分配函数
# ============================================================

def assign_task(task_description):

    print("\n")
    print("=" * 60)

    print(f"任务：{task_description}")

    print("=" * 60)

    # 让 Agent 分析任务并选择节点
    response = scheduler.run(f"""
请为以下任务选择最合适的计算节点：

任务描述：
{task_description}

要求：

1. 使用服务发现工具查询可用计算节点。
2. 列出所有可用节点。
3. 分析每个节点的特点。
4. 选择最合适的节点。
5. 说明选择理由。
6. 给出最终任务分配结果。

不要编造节点信息。
""")

    print("\n调度结果：")

    print(response)

    print("=" * 60)


# ============================================================
# 7. 测试不同类型的任务
# ============================================================

if __name__ == "__main__":

    # 任务一：深度学习训练
    assign_task(
        "训练一个大型深度学习模型，需要 GPU 支持"
    )

    # 任务二：大量文本处理
    assign_task(
        "处理大量文本数据，需要高内存"
    )

    # 任务三：轻量级数据分析
    assign_task(
        "运行轻量级数据分析任务"
    )
