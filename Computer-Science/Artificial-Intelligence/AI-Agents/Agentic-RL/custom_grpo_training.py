import re
from typing import List
from datasets import Dataset
from hello_agents.tools import RLTrainingTool
from hello_agents.rl import format_math_dataset

# ==========================================
# 1. 准备自己的原始数据集
# ==========================================

custom_data = [
    {
        "question": "What is 2+2?",
        "answer": "2+2=4. #### 4"
    },
    {
        "question": "What is 5+3?",
        "answer": "5+3=8. #### 8"
    },
    {
        "question": "What is 10+7?",
        "answer": "10+7=17. #### 17"
    }
]

# ==========================================
# 2. 将原始数据转换成 RL 格式
# ==========================================

raw_dataset = Dataset.from_list(custom_data)
rl_dataset = format_math_dataset(
    dataset=raw_dataset,
    format_type="rl",
    model_name="Qwen/Qwen3-0.6B"
)
print("RL 数据集加载成功！")
print(f"样本数量: {len(rl_dataset)}")
print(f"数据字段: {rl_dataset.column_names}")

# ==========================================
# 3. 定义自己的奖励函数
# ==========================================

def tolerant_reward(
    completions: List[str],
    **kwargs
) -> List[float]:
    """根据答案误差计算奖励"""
    # 获取每条数据对应的正确答案
    ground_truths = kwargs.get("ground_truth", [])
    rewards = []
    # 逐个比较模型答案和正确答案
    for completion, truth in zip(completions, ground_truths):
        # 默认奖励为 0
        reward = 0.0
        # 从模型生成的文本中提取数字
        numbers = re.findall(r'-?\d+\.?\d*', completion)
        if numbers:
            try:
                # 取最后一个数字作为模型答案
                pred = float(numbers[-1])
                # 转换正确答案
                truth_num = float(truth)
                # 计算预测答案和正确答案之间的误差
                error = abs(pred - truth_num)
                # 根据误差分配奖励
                if error < 0.01:
                    reward = 1.0
                elif error < 5.0:
                    reward = 0.5
                else:
                    reward = 0.0
            except ValueError:
                reward = 0.0
        rewards.append(reward)
    return rewards

# ==========================================
# 4. 创建工具并注册数据集和奖励函数
# ==========================================

rl_tool = RLTrainingTool()
# 注册数据集
rl_tool.register_dataset(
    "my_dataset",
    rl_dataset
)
# 注册奖励函数
rl_tool.register_reward_function(
    "my_dataset",
    tolerant_reward
)

# ==========================================
# 5. 使用 GRPO 算法训练模型
# ==========================================

result = rl_tool.run({
    "action": "train",
    "algorithm": "grpo",
    "model_name": "Qwen/Qwen3-0.6B",
    "dataset": "my_dataset",
    "output_dir": "./models/custom_grpo",
    "num_epochs": 2,
    "batch_size": 2,
    "use_lora": True
})

print("\n训练结果:")
print(result)