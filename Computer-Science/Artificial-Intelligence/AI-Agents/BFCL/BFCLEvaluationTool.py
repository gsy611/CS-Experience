
import json
from typing import Optional, Dict, Any

# 根据你安装的 HelloAgents 版本调整导入路径
from hello_agents.tools import Tool


class BFCLEvaluationTool(Tool):
    """BFCL 评估工具"""

    def __init__(
        self,
        local_data_path: Optional[str] = None,
        hf_dataset_id: Optional[str] = None
    ):

        super().__init__(
            name="bfcl_evaluation",
            description="评估智能体的工具调用能力"
        )

        self.local_data_path = local_data_path
        self.hf_dataset_id = hf_dataset_id

        self.dataset = None
        self.evaluator = None

        self.metrics_calculator = BFCLMetrics()

    def run(self, parameters: Dict[str, Any]) -> str:
        """执行 BFCL 评估"""

        try:

            # 1. 获取参数
            category = parameters.get(
                "category", "simple"
            )

            max_samples = parameters.get(
                "max_samples"
            )

            agent = parameters.get("agent")

            # 2. 参数验证
            if agent is None:
                raise ValueError(
                    "必须提供 agent 参数"
                )

            if max_samples is not None:
                if (
                    not isinstance(max_samples, int)
                    or isinstance(max_samples, bool)
                    or max_samples <= 0
                ):
                    raise ValueError(
                        "max_samples 必须是正整数"
                    )

            # 3. 加载数据集
            self.dataset = BFCLDataset(
                category=category,
                local_data_path=self.local_data_path,
                hf_dataset_id=self.hf_dataset_id
            )

            data = self.dataset.load()

            # 4. 创建评估器
            self.evaluator = BFCLEvaluator(data)

            # 5. 执行评估
            results = self.evaluator.evaluate(
                agent=agent,
                max_samples=max_samples
            )

            # 6. 计算指标
            metrics = self.metrics_calculator.compute_metrics(
                results["results"]
            )

            # 7. 整合结果
            output = {
                "category": category,
                "total_samples": results["total_samples"],
                "correct_samples": results["correct_samples"],
                "metrics": metrics,
                "results": results["results"]
            }

            # 8. 返回 JSON
            return json.dumps(
                output,
                ensure_ascii=False,
                indent=2,
                default=str
            )

        except Exception as e:

            return json.dumps(
                {
                    "success": False,
                    "error": str(e)
                },
                ensure_ascii=False,
                indent=2
            )
