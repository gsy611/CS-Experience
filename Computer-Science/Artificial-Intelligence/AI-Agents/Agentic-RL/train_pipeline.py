"""
完整的 Agentic RL 训练流程
从数据准备到模型评估的端到端示例
"""
import json
from datetime import datetime
from hello_agents.tools import RLTrainingTool

# ==========================================
# 1. Agentic RL Training Pipeline
# ==========================================

class AgenticRLPipeline:
    """Agentic RL 训练流水线"""
    def __init__(self, config_path="config.json"):
        # 初始化训练工具
        self.rl_tool = RLTrainingTool()
        # 加载配置文件
        self.config = self.load_config(config_path)
        # 保存每个阶段的训练结果
        self.results = {}

    # ======================================
    # 加载配置文件
    # ======================================

    def load_config(self, config_path):
        """加载 JSON 配置文件"""
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # ======================================
    # 日志功能
    # ======================================

    def log(self, message):
        """打印带时间戳的日志"""
        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        print(f"[{timestamp}] {message}")

    # ======================================
    # 处理训练工具返回结果
    # ======================================

    def parse_result(self, result):
        """兼容 JSON 字符串和字典返回值"""
        if isinstance(result, str):
            return json.loads(result)
        return result

    # ======================================
    # 阶段1：数据准备
    # ======================================

    def stage1_prepare_data(self):
        self.log("=" * 50)
        self.log("阶段1:数据准备")
        self.log("=" * 50)
        # 加载数据集
        result = self.rl_tool.run({
            "action": "load_dataset",
            "format": "sft",
            "max_samples": self.config["data"]["max_samples"]

        })
        # 解析结果
        dataset_info = self.parse_result(result)
        self.log("✓ 数据集加载完成")
        self.log(
            f" - 样本数: {dataset_info['dataset_size']}"
        )
        self.log(
            f" - 格式: {dataset_info['format']}"
        )
        self.log(
            f" - 数据列: "
            f"{', '.join(dataset_info['sample_keys'])}"
        )
        self.results["data"] = dataset_info
        return dataset_info
    # ======================================
    # 阶段2：SFT 训练
    # ======================================

    def stage2_sft_training(self):
        self.log("\n" + "=" * 50)
        self.log("阶段2:SFT训练")
        self.log("=" * 50)
        sft_config = self.config["sft"]
        # 执行 SFT 训练
        result = self.rl_tool.run({
            "action": "train",
            "algorithm": "sft",
            # 基础模型
            "model_name": self.config["model"]["base_model"],
            # 模型保存路径
            "output_dir": sft_config["output_dir"],
            # 训练样本数
            "max_samples": self.config["data"]["max_samples"],
            # 训练参数
            "num_epochs": sft_config["num_epochs"],
            "batch_size": sft_config["batch_size"],
            "use_lora": True,
            # 训练监控
            "use_wandb": self.config["monitoring"]["use_wandb"],
            "use_tensorboard": self.config["monitoring"]["use_tensorboard"],
            "wandb_project": self.config["monitoring"]["wandb_project"]
        })
        result_data = self.parse_result(result)
        self.log("✓ SFT训练完成")
        self.log(
            f" - 模型路径: {result_data['output_dir']}"
        )
        self.log(
            f" - 状态: {result_data['status']}"
        )
        self.results["sft_training"] = result_data
        return result_data["output_dir"]

    # ======================================
    # 阶段3：SFT 模型评估
    # ======================================

    def stage3_sft_evaluation(self, model_path):
        self.log("\n" + "=" * 50)
        self.log("阶段3:SFT模型评估")
        self.log("=" * 50)
        # 执行模型评估
        result = self.rl_tool.run({
            "action": "evaluate",
            "model_path": model_path,
            "max_samples": self.config["eval"]["max_samples"],
            "use_lora": True

        })
        eval_data = self.parse_result(result)
        self.log("✓ SFT评估完成")
        self.log(
            f" - 准确率: {eval_data['accuracy']}"
        )
        self.log(
            f" - 平均奖励: {eval_data['average_reward']}"
        )
        self.results["sft_evaluation"] = eval_data
        return eval_data

    # ======================================
    # 阶段4：GRPO 训练
    # ======================================

    def stage4_grpo_training(self, sft_model_path):
        self.log("\n" + "=" * 50)
        self.log("阶段4:GRPO训练")
        self.log("=" * 50)
        grpo_config = self.config["grpo"]
        # 执行 GRPO 训练
        result = self.rl_tool.run({
            "action": "train",
            "algorithm": "grpo",
            # 使用 SFT 训练好的模型
            "model_name": sft_model_path,
            # GRPO 模型保存路径
            "output_dir": grpo_config["output_dir"],
            # 训练样本数
            "max_samples": self.config["data"]["max_samples"],
            # 训练参数
            "num_epochs": grpo_config["num_epochs"],
            "batch_size": grpo_config["batch_size"],
            "learning_rate": grpo_config["learning_rate"],
            "use_lora": True,
            "lora_rank": 16,
            "lora_alpha": 32,
            # GRPO 特有参数
            "num_generations": grpo_config["num_generations"],
            "max_new_tokens": grpo_config["max_new_tokens"],
            "temperature": grpo_config["temperature"],
            "kl_coef": grpo_config["kl_coef"],
            "clip_range": grpo_config["clip_range"],
            # 奖励函数
            "reward_type": grpo_config["reward_type"],
            "reward_config": grpo_config["reward_config"],
            # 训练监控
            "use_wandb": self.config["monitoring"]["use_wandb"],
            "use_tensorboard": self.config["monitoring"]["use_tensorboard"],
            "wandb_project": self.config["monitoring"]["wandb_project"]

        })
        result_data = self.parse_result(result)
        self.log("✓ GRPO训练完成")
        self.log(
            f" - 模型路径: {result_data['output_dir']}"
        )
        self.log(
            f" - 状态: {result_data['status']}"
        )
        self.results["grpo_training"] = result_data
        return result_data["output_dir"]

    # ======================================
    # 阶段5：GRPO 模型评估
    # ======================================

    def stage5_grpo_evaluation(self, model_path):
        self.log("\n" + "=" * 50)
        self.log("阶段5:GRPO模型评估")
        self.log("=" * 50)
        # 执行模型评估
        result = self.rl_tool.run({
            "action": "evaluate",
            "model_path": model_path,
            "max_samples": self.config["eval"]["max_samples"],
            "use_lora": True

        })
        eval_data = self.parse_result(result)
        self.log("✓ GRPO评估完成")
        self.log(
            f" - 准确率: {eval_data['accuracy']}"
        )
        self.log(
            f" - 平均奖励: {eval_data['average_reward']}"
        )
        self.results["grpo_evaluation"] = eval_data
        return eval_data

    # ======================================
    # 阶段6：保存训练结果
    # ======================================

    def stage6_save_results(self):

        self.log("\n" + "=" * 50)
        self.log("阶段6:保存训练结果")
        self.log("=" * 50)
        # 保存所有阶段的结果
        results_path = "training_results.json"
        with open(results_path, "w", encoding="utf-8") as f:
            json.dump(
                self.results,
                f,
                indent=2,
                ensure_ascii=False
            )
        self.log(
            f"✓ 结果已保存到: {results_path}"
        )

    # ======================================
    # 执行完整训练流程
    # ======================================

    def run(self):
        """执行完整的 Agentic RL Pipeline"""
        try:

            # 阶段1：数据准备
            self.stage1_prepare_data()
            # 阶段2：SFT训练
            sft_model_path = self.stage2_sft_training()
            # 阶段3：SFT评估
            self.stage3_sft_evaluation(sft_model_path)
            # 阶段4：GRPO训练
            grpo_model_path = self.stage4_grpo_training(
                sft_model_path
            )
            # 阶段5：GRPO评估
            self.stage5_grpo_evaluation(grpo_model_path)
            # 阶段6：保存结果
            self.stage6_save_results()
            self.log("\n" + "=" * 50)
            self.log("✓ 完整训练流程完成！")
            self.log("=" * 50)
        except Exception as e:
            self.log(f"\n✗ 训练失败: {str(e)}")
            raise


# ==========================================
# 2. 创建配置文件
# ==========================================

if __name__ == "__main__":
    config = {
        # 基础模型
        "model": {
            "base_model": "Qwen/Qwen3-0.6B"

        },
        # 数据配置
        "data": {
            "max_samples": 1000

        },
        # SFT 配置
        "sft": {
            "output_dir": "./models/sft_model",
            "num_epochs": 3,
            "batch_size": 8

        },
        # GRPO 配置
        "grpo": {
            "output_dir": "./models/grpo_model",
            "num_epochs": 3,
            "batch_size": 4,
            "learning_rate": 1e-5,
            "num_generations": 4,
            "max_new_tokens": 512,
            "temperature": 0.8,
            "kl_coef": 0.05,
            "clip_range": 0.2,
            "reward_type": "combined",
            "reward_config": {
                "components": [
                    {
                        "type": "accuracy",
                        "weight": 1.0
                    },
                    {
                        "type": "length_penalty",
                        "weight": 0.5,
                        "target_length": 200
                    },
                    {
                        "type": "step",
                        "weight": 0.3,
                        "step_bonus": 0.1
                    }
                ]
            }
        },
        # 评估配置
        "eval": {
            "max_samples": 200,
            "sft_accuracy_threshold": 0.40
        },
        # 训练监控配置
        "monitoring": {
            "use_wandb": False,
            "use_tensorboard": True,
            "wandb_project": "agentic-rl-pipeline"
        }
    }
    # 保存 config.json
    with open("config.json", "w", encoding="utf-8") as f:
        json.dump(
            config,
            f,
            indent=2,
            ensure_ascii=False
        )

    print("配置文件 config.json 创建完成！")
    # 创建训练流水线
    pipeline = AgenticRLPipeline("config.json")
    # 启动完整训练
    pipeline.run()
