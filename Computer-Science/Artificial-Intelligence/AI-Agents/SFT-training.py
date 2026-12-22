from hello_agents.tools import RLTrainingTool

# 1. 创建训练工具
rl_tool = RLTrainingTool()
# 2. 开始 SFT 训练
result = rl_tool.run({
    # 训练配置
    "action": "train",
    "algorithm": "sft",

    # 模型配置
    "model_name": "Qwen/Qwen3-0.6B",
    "output_dir": "./models/sft_model",

    # 数据配置
    "max_samples": 100,

    # 训练参数
    "num_epochs": 3,
    "batch_size": 4,
    "learning_rate": 5e-5,

    # LoRA 配置
    "use_lora": True,
    "lora_rank": 8,
    "lora_alpha": 16

})
# 3. 查看训练结果
print("\n✓ 训练完成!")
print(f"模型保存路径: {result['model_path']}")
print(f"训练样本数: {result['num_samples']}")
print(f"训练轮数: {result['num_epochs']}")
print(f"最终损失: {result['final_loss']:.4f}")