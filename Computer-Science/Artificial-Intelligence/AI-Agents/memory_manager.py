"""负责核心的记忆管理逻辑"""
from memory_models import (
    MemoryItem,
    MemoryConfig
)
from working_memory import (
    WorkingMemory
)
from episodic_memory import (
    EpisodicMemory
)
from semantic_memory import (
    SemanticMemory
)
from perceptual_memory import (
    PerceptualMemory
)
class MemoryManager:
    """
    Memory系统核心管理器
    他负责管理：
    WorkingMemory
    EpisodicMemory
    SemanticMemory
    PerceptualMemory
    """
    def __init__(
        self,
        config=None,
        user_id="default_user",
        enable_working=True,
        enable_episodic=True,
        enable_semantic=True,
        enable_perceptual=False
    ):
        self.config = (
            config
            or MemoryConfig()
        )
        self.user_id = user_id
        # =========================
        # 创建四种Memory
        # =========================
        self.memory_types = {}
        if enable_working:
            self.memory_types[
                "working"
            ] = WorkingMemory(
                self.config
            )
        if enable_episodic:
            self.memory_types[
                "episodic"
            ] = EpisodicMemory(
                self.config
            )
        if enable_semantic:
            self.memory_types[
                "semantic"
            ] = SemanticMemory(
                self.config
            )
        if enable_perceptual:
            self.memory_types[
                "perceptual"
            ] = PerceptualMemory(
                self.config
            )
    # =========================
    # 添加Memory
    # =========================
    def add_memory(
        self,
        content="",
        memory_type="working",
        importance=0.5,
        metadata=None,
        auto_classify=False
    ):
        if metadata is None:
            metadata = {}
        memory = MemoryItem(
            content=content,
            memory_type=memory_type,
            importance=importance,
            metadata=metadata
        )
        # 自动分类
        if auto_classify:
            memory_type = (
                self._classify_memory(
                    content
                )
            )
            memory.memory_type = (
                memory_type
            )
        manager = (
            self.memory_types.get(
                memory_type
            )
        )
        if manager is None:
            raise ValueError(
                f"不支持的记忆类型: "
                f"{memory_type}"
            )
        return manager.add(
            memory
        )
    # =========================
    # 搜索
    # =========================
    def retrieve_memories(
        self,
        query,
        limit=5,
        memory_types=None,
        min_importance=0.1
    ):
        if memory_types is None:
            memory_types = list(
                self.memory_types.keys()
            )
        all_results = []
        for memory_type in memory_types:
            manager = (
                self.memory_types.get(
                    memory_type
                )
            )
            if manager is None:
                continue
            results = manager.retrieve(
                query=query,
                limit=limit
            )
            for memory in results:
                if (
                    memory.importance
                    >= min_importance
                ):
                    all_results.append(
                        memory
                    )
        # 简单排序
        all_results.sort(
            key=lambda x: x.importance,
            reverse=True
        )
        return all_results[:limit]
    # =========================
    # 删除
    # =========================
    def remove_memory(
        self,
        memory_id
    ):
        for manager in (
            self.memory_types.values()
        ):
            if hasattr(
                manager,
                "memories"
            ):
                memories = (
                    manager.memories
                )
                if isinstance(
                    memories,
                    dict
                ):
                    if memory_id in memories:
                        del memories[
                            memory_id
                        ]
                        return True
                elif isinstance(
                    memories,
                    list
                ):
                    for memory in memories:
                        if (
                            memory.id
                            ==
                            memory_id
                        ):
                            memories.remove(
                                memory
                            )
                            return True

        return False
    # =========================
    # 遗忘
    # =========================
    def forget_memories(
        self,
        strategy="importance_based",
        threshold=0.1,
        max_age_days=30
    ):
        count = 0
        if strategy == "importance_based":
            for manager in (
                self.memory_types.values()
            ):
                if not hasattr(
                    manager,
                    "memories"
                ):
                    continue
                memories = (
                    manager.memories
                )
                if isinstance(
                    memories,
                    list
                ):
                    before = len(memories)
                    memories[:] = [
                        memory
                        for memory in memories
                        if memory.importance
                        >= threshold
                    ]
                    count += (
                        before-len(memories)
                    )

        return count
    # =========================
    # 整合
    # =========================
    def consolidate_memories(
        self,
        from_type="working",
        to_type="episodic",
        importance_threshold=0.7
    ):
        source = (
            self.memory_types.get(
                from_type
            )
        )
        target = (
            self.memory_types.get(
                to_type
            )
        )
        if source is None:
            return 0
        if target is None:
            return 0
        count = 0
        if not hasattr(
            source,
            "memories"
        ):
            return 0
        memories = source.memories
        if not isinstance(
            memories,
            list
        ):
            return 0
        for memory in list(
            memories
        ):
            if (
                memory.importance
                >= importance_threshold
            ):
                target.add(
                    memory
                )
                memories.remove(
                    memory
                )
                count += 1
        return count
    # =========================
    # 自动分类
    # =========================
    def _classify_memory(
        self,
        content
    ):
        if "今天" in content:
            return "episodic"
        if "用户" in content:
            return "semantic"
        return "working"
    # =========================
    # 统计
    # =========================
    def stats(self):
        result = {}
        for name, manager in (
            self.memory_types.items()
        ):
            result[name] = (
                manager.count()
            )
        return result
    # =========================
    # 清空
    # =========================
    def clear_all(self):
        for manager in (
            self.memory_types.values()
        ):
            manager.clear()