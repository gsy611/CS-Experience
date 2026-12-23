import os
from hello_agents.tools import RLTrainingTool

# ==========================================
# 1. 初始化训练工具
# ==========================================

rl_tool = RLTrainingTool()

# ==========================================
# 2. 配置 Weights & Biases（可选）
# ==========================================
# 如果不使用 wandb，可以删除这部分
os.environ["WANDB_PROJECT"] = "hello-agents-grpo"
os.environ["WANDB_LOG_MODEL"] = "false"


# ==========================================
# 3. 配置 GRPO 训练
# ==========================================

result = rl_tool.run({
    # ---------- 基础配置 ----------
    "action": "train",
    "algorithm": "grpo",

    # ---------- 模型配置 ----------
    # 使用之前 SFT 训练好的模型作为初始模型
    "model_name": "./models/sft_full",

    # GRPO 训练后的模型保存位置
    "output_dir": "./models/grpo_full",

    # ---------- 数据配置 ----------
    # None 表示使用全部训练数据
    "max_samples": None,

    # ---------- 基础训练参数 ----------
    "num_epochs": 3,
    "batch_size": 4,
    "learning_rate": 1e-5,
    "warmup_ratio": 0.1,

    # ---------- GRPO 特有参数 ----------
    # 每个问题生成 4 个答案
    "num_generations": 4,

    # 每个答案最多生成 512 个 token
    "max_new_tokens": 512,

    # 控制生成随机性
    "temperature": 0.8,

    # KL 散度惩罚系数
    "kl_coef": 0.05,

    # 策略比率裁剪范围
    "clip_range": 0.2,

    # ---------- LoRA 配置 ----------
    "use_lora": True,
    "lora_rank": 16,
    "lora_alpha": 32,

    # ---------- 奖励函数配置 ----------
    "reward_type": "combined",

    "reward_config": {
        "components": [

            # 准确率奖励
            {
                "type": "accuracy",
                "weight": 1.0
            },

            # 长度惩罚
            {
                "type": "length_penalty",
                "weight": 0.5,
                "target_length": 200
            },

            # 步骤奖励
            {
                "type": "step",
                "weight": 0.3,
                "step_bonus": 0.1
            }
        ]
    },

    # ---------- 日志与保存 ----------
    "save_steps": 500,
    "logging_steps": 100

})

# ==========================================
# 4. 输出训练结果
# ==========================================

print("\n========== GRPO Training Completed ==========")
print(f"模型保存路径: {result['model_path']}")
print(f"训练样本数: {result['num_samples']}")
print(f"训练轮数: {result['num_epochs']}")
print(f"平均奖励: {result['average_reward']:.4f}")
