
import json

# 创建 Agent
agent = TestAgent()

# 创建评估工具
tool = BFCLEvaluationTool(
    local_data_path="./data"
)

# 执行评估
result = tool.run({
    "category": "simple",
    "max_samples": 10,
    "agent": agent
})

# 输出结果
print(result)
