from datetime import datetime
from memory_models import (
    MemoryItem,
    Episode
)
class EpisodicMemory:
    """
    情景记忆
    保存：具体事件,时间,Session,上下文
    存储结构：字典 + 会话索引
    无容量限制
    打分方式：(相关性*0.8 + 近因*0.2) * 重要性
    """
    def __init__(self, config):
        self.memories = {}
        self.sessions = {}
    # =========================
    # 添加
    # =========================
    def add(
        self,
        memory_item: MemoryItem
    ):
        session_id = memory_item.metadata.get(
            "session_id",
            "default"
        )
        episode = Episode(
            episode_id=memory_item.id,
            session_id=session_id,
            timestamp=memory_item.timestamp,
            content=memory_item.content,
            context=memory_item.metadata
        )
        self.memories[
            episode.episode_id
        ] = episode
        # 创建Session
        if session_id not in self.sessions:
            self.sessions[
                session_id
            ] = []
        self.sessions[
            session_id
        ].append(
            episode.episode_id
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
        results = []
        for episode in self.memories.values():
            score = (
                self._calculate_score(
                    query,
                    episode
                )
            )
            if score > 0:
                memory_item = MemoryItem(
                    id=episode.episode_id,
                    content=episode.content,
                    memory_type="episodic",
                    timestamp=episode.timestamp,
                    importance=episode.context.get(
                        "importance",
                        0.5
                    ),
                    metadata=episode.context
                )
                results.append(
                    (
                        score,
                        memory_item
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
    # 计算分数
    # =========================
    def _calculate_score(
        self,
        query,
        episode
    ):
        content = (
            episode.content.lower()
        )
        query = query.lower()
        if query in content:
            relevance = 1.0
        else:
            words = query.split()
            matched = sum(
                1
                for word in words
                if word in content
            )
            if not words:
                relevance = 0
            else:
                relevance = (
                    matched / len(words)
                )
        # 时间近因性
        recency = (
            self._calculate_recency(
                episode.timestamp
            )
        )
        importance = episode.context.get(
            "importance",0.5
        )
        importance_weight = (
            0.8 + importance * 0.4
        )
        # 对应资料中的思想：
        #
        # (相关性 × 0.8
        #  + 时间近因性 × 0.2)
        # × 重要性权重
        score = (
            relevance * 0.8+recency * 0.2
        ) * importance_weight
        return score
    # =========================
    # 时间近因性
    # =========================
    def _calculate_recency(
        self,
        timestamp
    ):
        try:
            memory_time = (
                datetime.fromisoformat(
                    timestamp
                )
            )
            age_hours = (
                datetime.now() - memory_time
            ).total_seconds() / 3600
            return max(
                0.1,1 / (1 + age_hours)
            )
        except Exception:

            return 0.5
    # =========================
    # 清空
    # =========================
    def clear(self):
        self.memories.clear()
        self.sessions.clear()
    # =========================
    # 数量
    # =========================
    def count(self):
        return len(self.memories)