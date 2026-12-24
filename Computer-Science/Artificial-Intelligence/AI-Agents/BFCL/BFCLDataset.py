
import json
import os
from typing import Optional, List, Dict, Any


class BFCLDataset:
    """BFCL 数据集加载器"""

    def __init__(
        self,
        category: str = "simple",
        local_data_path: Optional[str] = None,
        hf_dataset_id: Optional[str] = None
    ):
        self.category = category
        self.local_data_path = local_data_path
        self.hf_dataset_id = hf_dataset_id
        self.data: List[Dict[str, Any]] = []

    def load(self) -> List[Dict[str, Any]]:
        """加载数据集"""

        # 1. 优先从本地加载
        if self.local_data_path:
            if os.path.exists(self.local_data_path):
                self.data = self._load_from_local()
                return self.data

            print("本地数据不存在，尝试从 Hugging Face 加载")

        # 2. 本地不存在时，从 Hugging Face 加载
        self.data = self._load_from_huggingface()

        return self.data

    def _load_from_local(self) -> List[Dict[str, Any]]:
        """从本地 JSON / JSONL 文件加载"""

        path = self.local_data_path

        # 如果传入的是目录，自动寻找文件
        if os.path.isdir(path):
            json_path = os.path.join(
                path, f"{self.category}.json"
            )

            jsonl_path = os.path.join(
                path, f"{self.category}.jsonl"
            )

            if os.path.exists(json_path):
                path = json_path
            elif os.path.exists(jsonl_path):
                path = jsonl_path
            else:
                raise FileNotFoundError(
                    f"找不到 {self.category}.json 或 "
                    f"{self.category}.jsonl"
                )

        # JSON 格式
        if path.endswith(".json"):
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

        # JSONL 格式：每一行都是一条 JSON 数据
        elif path.endswith(".jsonl"):
            data = []

            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        data.append(json.loads(line))

        else:
            raise ValueError("只支持 JSON 或 JSONL 文件")

        if isinstance(data, dict):
            data = data.get("data", [])

        return data

    def _load_from_huggingface(self) -> List[Dict[str, Any]]:
        """从 Hugging Face 加载"""

        try:
            from datasets import load_dataset

            if not self.hf_dataset_id:
                raise ValueError(
                    "请提供有效的 hf_dataset_id"
                )

            dataset = load_dataset(
                self.hf_dataset_id,
                split=self.category
            )

            return [dict(item) for item in dataset]

        except Exception as e:
            raise RuntimeError(
                f"Hugging Face 数据集加载失败: {e}"
            ) from e
