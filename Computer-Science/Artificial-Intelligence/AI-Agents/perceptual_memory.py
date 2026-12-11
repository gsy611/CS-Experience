from memory_models import MemoryItem
class PerceptualMemory:
    """
    感知记忆
    支持：
    text
    image
    audio
    存储结构：按模态分的三个列表
    无容量限制
    打分方式：完整匹配 * 重要性
    """
    def __init__(self, config):
        self.memories = {
            "text": [],
            "image": [],
            "audio": []
        }
    # =========================
    # 添加
    # =========================
    def add(
        self,
        memory_item: MemoryItem
    ):
        modality = (
            memory_item.metadata.get(
                "modality",
                "text"
            )
        )
        if modality not in self.memories:
            modality = "text"
        self.memories[
            modality
        ].append(
            memory_item
        )
        return memory_item.id
    # =========================
    # 搜索
    # =========================
    def retrieve(
        self,
        query,
        limit=5,
        **kwargs
    ):
        target_modality = (
            kwargs.get(
                "target_modality"
            )
        )
        if target_modality:
            memories = self.memories.get(
                target_modality,
                []
            )
        else:
            memories = []
            for items in self.memories.values():

                memories.extend(items)
        results = []
        for memory in memories:
            if query.lower() in memory.content.lower():

                score = 1.0
            else:
                score = 0.0
            if score <= 0:
                continue
            importance_weight = (
                0.8+memory.importance * 0.4
            )
            combined_score = (
                score*importance_weight
            )
            results.append(
                (
                    combined_score,
                    memory
                )
            )
        results.sort(
            key=lambda x: x[0],
            reverse=True
        )
        return [
            memory
            for _, memory
            in results[:limit]
        ]
    # =========================
    # 清空
    # =========================
    def clear(self):
        for items in self.memories.values():
            items.clear()
    # =========================
    # 数量
    # =========================
    def count(self):
        return sum(
            len(items)
            for items
            in self.memories.values()
        )