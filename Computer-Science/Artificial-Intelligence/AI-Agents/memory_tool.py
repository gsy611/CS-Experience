"""实现的是一个MemoryTool,他的作用是提供一个统一的记忆操作接口"""
from datetime import datetime
from memory_manager import MemoryManager
from memory_models import MemoryConfig
class MemoryTool:

    """
    Memory工具
    对外提供统一接口：
    add
    search
    summary
    stats
    remove
    forget
    consolidate
    clear_all
    """
    def __init__(self,user_id="default_user",memory_config=None,memory_types=None):#创建对象时自动执行
        self.user_id=user_id
        self.memory_config=(memory_config or MemoryConfig())#or 右边会创建一个默认配置。
        if memory_types is None:
            memory_types=["working","episodic","semantic"]
        self.memory_types=(memory_types)
        self.current_session_id=None
        self.memory_manager=MemoryManager(
            config=self.memory_config,
            user_id=user_id,
            enable_working=("working"in memory_types),
            enable_episodic=("episodic"in memory_types),
            enable_semantic=("semantic"in memory_types),
            enable_perceptual=("perceptual"in memory_types)
            )
    # =========================
    # 统一入口
    # =========================
    def execute(self,action,**kwargs):# **kwargs把字典重新展开成参数
        if action=="add":
            return self._add_memory(**kwargs)# 方法名前的 _ 表示“仅供内部使用”
        elif action=="search":
            return self._search_memory(**kwargs)
        elif action=="summary":
            return self._get_summary(**kwargs)
        elif action=="stats":
            return self._get_stats(**kwargs)
        elif action=="remove":
            return self._remove_memory(**kwargs)
        elif action=="forget":
            return self._forget(**kwargs)
        elif action=="consolidate":
            return self._consolidate(**kwargs)
        elif action == "clear_all":
            return self._clear_all(**kwargs)
        else:
            return (f"不支持的操作: "f"{action}")
    # =========================
    # ADD
    # =========================
    def _add_memory(
        self,
        content="",
        memory_type="working",
        importance=0.5,
        file_path=None,
        modality=None,
        **metadata # 其他多余的参数都收进 metadata 字典
    ):
        try:#开始捕捉异常
            # 创建Session
            if (
                self.current_session_id is None
            ):
                self.current_session_id = (
                    "session_"+datetime.now().strftime("%Y%m%d_%H%M%S")
                )
            # 感知记忆
            if (
                memory_type=="perceptual"
                and
                file_path
            ):
                inferred = (
                    modality
                    or
                    self._infer_modality(file_path)
                )
                metadata[
                    "modality"
                ] = inferred #优先用传入的modailty,否则根据扩展名推断

                metadata[
                    "raw_data"
                ] = file_path
            # 添加Session信息
            metadata.update({
                "session_id":
                    self.current_session_id,
                "timestamp":
                    datetime.now().isoformat(),
                "importance":
                    importance,
                "user_id":
                    self.user_id
            })
            memory_id = (
                self.memory_manager.add_memory(
                    content=content,
                    memory_type=memory_type,
                    importance=importance,
                    metadata=metadata,
                    auto_classify=False
                )
            )
            return (
                f"记忆已添加 "
                f"(ID: "f"{memory_id[:8]}...)"# 只显示ID的前 8 位
            )
        except Exception as e:
            return (
                f"添加记忆失败: "
                f"{str(e)}"
            )
    # =========================
    # SEARCH
    # =========================
    def _search_memory(
        self,
        query,
        limit=5,
        memory_types=None,
        memory_type=None,
        min_importance=0.1
    ):
        try:
            if (
                memory_type
                and
                not memory_types
            ):
                memory_types = [
                    memory_type
                ]
            results = (
                self.memory_manager
                .retrieve_memories(
                    query=query,
                    limit=limit,
                    memory_types=memory_types,
                    min_importance=min_importance
                )
            )
            if not results:
                return (
                    f"未找到与 "
                    f"'{query}' "
                    f"相关的记忆"
                )
            formatted_results = []
            formatted_results.append(
                f"找到 "
                f"{len(results)} "
                f"条相关记忆:"
            )
            labels = {
                "working":
                    "工作记忆",
                "episodic":
                    "情景记忆",
                "semantic":
                    "语义记忆",
                "perceptual":
                    "感知记忆"
            }
            for i, memory in enumerate(
                results,1
            ):
                label = labels.get(
                    memory.memory_type,
                    memory.memory_type
                )
                content = (
                    memory.content
                )
                if len(content) > 80:
                    content = (
                        content[:80]
                        +
                        "..."
                    )
                formatted_results.append(
                    f"{i}. "
                    f"[{label}] "
                    f"{content} "
                    f"(重要性: "
                    f"{memory.importance:.2f})"
                )
            return "\n".join(
                formatted_results
            )
        except Exception as e:
            return (
                f"搜索记忆失败: "
                f"{str(e)}"
            )
    # =========================
    # SUMMARY
    # =========================
    def _get_summary(
        self,
        **kwargs
    ):
        stats = (
            self.memory_manager.stats()
        )
        total = sum(
            stats.values()
        )
        lines = [
            "Memory Summary",
            "",
            f"用户: {self.user_id}",
            f"总记忆数量: {total}",
            ""
        ]
        for memory_type, count in (
            stats.items()
        ):
            lines.append(
                f"{memory_type}: "
                f"{count}"
            )
        return "\n".join(lines)
    # =========================
    # STATS
    # =========================
    def _get_stats(self,**kwargs):
        return str(
            self.memory_manager.stats()
        )
    # =========================
    # REMOVE
    # =========================
    def _remove_memory(self,memory_id,**kwargs):
        success = (
            self.memory_manager.remove_memory(
                memory_id
            )
        )
        if success:
            return "记忆已删除"
        return "未找到该记忆"
    # =========================
    # FORGET
    # =========================
    def _forget(
        self,
        strategy="importance_based",
        threshold=0.1,
        max_age_days=30
    ):
        try:
            count = (
                self.memory_manager.forget_memories(
                    strategy=strategy,
                    threshold=threshold,
                    max_age_days=max_age_days
                )
            )
            return (
                f"已遗忘 "
                f"{count} "
                f"条记忆 "
                f"(策略: {strategy})"
            )
        except Exception as e:
            return (
                f"遗忘记忆失败: "
                f"{str(e)}"
            )
    # =========================
    # CONSOLIDATE（整合）(将重要的短期记忆提升为长期记忆)
    # =========================
    def _consolidate(
        self,
        from_type="working",
        to_type="episodic",
        importance_threshold=0.7
    ):
        try:
            count = (
                self.memory_manager.consolidate_memories(
                    from_type=from_type,
                    to_type=to_type,
                    importance_threshold=importance_threshold
                )
            )
            return (
                f"已整合 "
                f"{count} "
                f"条记忆 "
                f"({from_type} → "
                f"{to_type}, "
                f"阈值="
                f"{importance_threshold})"
            )
        except Exception as e:
            return (
                f"整合记忆失败: "
                f"{str(e)}"
            )
    # =========================
    # CLEAR
    # =========================
    def _clear_all(
        self,
        **kwargs
    ):
        self.memory_manager.clear_all()
        return "所有记忆已清空"
    # =========================
    # 判断文件类型
    # =========================
    def _infer_modality(
        self,
        file_path
    ):
        path = file_path.lower()
        if path.endswith(
            (".png", ".jpg", ".jpeg")
        ):
            return "image"
        if path.endswith(
            (".mp3", ".wav", ".flac")
        ):
            return "audio"
        return "text"