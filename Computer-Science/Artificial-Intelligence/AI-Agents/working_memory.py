from datetime import datetime
from memory_models import MemoryItem
class WorkingMemory:
    """
    工作记忆
    特点：
    1. 纯内存存储,访问速度极快
    2. 容量有限
    3. TTL自动清理过期记忆
    4. 根据相关性进行搜索
    5. 存储结构：列表
    6. 打分方式：关键词 * 时间衰减 * 重要性
    """
    def __init__(self, config):
        self.max_capacity = (
            config.working_memory_capacity
        )
        self.max_age_minutes = (
            config.working_memory_ttl
        )
        self.memories = []
    # =========================
    # 添加记忆
    # =========================
    def add(self, memory_item: MemoryItem):
        self._expire_old_memories()#先删掉过期的记忆
        # 如果达到最大容量
        if len(self.memories) >= self.max_capacity:
            self._remove_lowest_priority_memory()
        self.memories.append(memory_item)
        return memory_item.id
    # =========================
    # 搜索记忆
    # =========================
    def retrieve(
        self,
        query: str,
        limit: int = 5,
        **kwargs
    ):
        self._expire_old_memories()
        # 计算综合分数
        scored_memories = []
        for memory in self.memories:
            keyword_score = (
                self._calculate_keyword_score(
                    query,
                    memory.content
                )
            )
            if keyword_score <= 0:
                continue
            time_decay = (
                self._calculate_time_decay(
                    memory.timestamp
                )
            )
            importance_weight = (
                0.8 +
                memory.importance * 0.4
            )
            final_score = (
                keyword_score
                * time_decay
                * importance_weight
            )
            scored_memories.append(
                (
                    final_score,
                    memory
                )
            )
        scored_memories.sort(
            key=lambda x: x[0],
            reverse=True
        )
        return [
            memory
            for _, memory
            in scored_memories[:limit]
        ]
    # =========================
    # 关键词匹配
    # =========================
    def _calculate_keyword_score(
        self,
        query,
        content
    ):
        query = query.lower()
        content = content.lower()
        # 如果完整查询出现
        if query in content:
            return 1.0
        # 简单分词
        query_words = query.split()
        if not query_words:
            return 0.0
        matched = 0
        for word in query_words:
            if word in content:
                matched += 1
        return matched / len(query_words)
    # =========================
    # 时间衰减
    # =========================
    def _calculate_time_decay(
        self,
        timestamp
    ):
        try:
            memory_time = datetime.fromisoformat(
                timestamp
            )
            current_time = datetime.now()
            age_minutes = (
                current_time - memory_time
            ).total_seconds() / 60
            if age_minutes < 0:
                age_minutes = 0
            # 简单衰减
            decay = 1 / (
                1 + age_minutes / 60
            )
            return max(
                0.1,
                decay
            )
        except Exception:
            return 0.5
    # =========================
    # 清理过期记忆
    # =========================
    def _expire_old_memories(self):
        current_time = datetime.now()
        valid_memories = []
        for memory in self.memories:
            try:
                memory_time = (
                    datetime.fromisoformat(
                        memory.timestamp
                    )
                )
                age_minutes = (
                    current_time - memory_time
                ).total_seconds() / 60
                if (
                    age_minutes
                    <= self.max_age_minutes
                ):
                    valid_memories.append(
                        memory
                    )
            except Exception:
                valid_memories.append(
                    memory
                )
        self.memories = valid_memories
    # =========================
    # 删除最不重要的记忆
    # =========================
    def _remove_lowest_priority_memory(self):
        if not self.memories:
            return
        lowest = min(
            self.memories,
            key=lambda x: x.importance
        )
        self.memories.remove(
            lowest
        )
    # =========================
    # 清空
    # =========================
    def clear(self):
        self.memories.clear()
    # =========================
    # 数量
    # =========================
    def count(self):
        return len(self.memories)