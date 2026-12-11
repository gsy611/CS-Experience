import re
from memory_models import (
    MemoryItem,
    Entity,
    Relation
)
class SemanticMemory:
    """
    语义记忆
    保存：
    1. 抽象知识
    2. 概念
    3. Entity
    4. Relation
    存储结构：字典 + 实体 + 关系
    无容量限制
    打分方式：(词重合*0.7 + 关系*0.3) * 重要性
    """
    def __init__(self, config):
        self.memories = {}
        self.entities = {}
        self.relations = []
    # =========================
    # 添加
    # =========================
    def add(
        self,
        memory_item: MemoryItem
    ):
        self.memories[
            memory_item.id
        ] = memory_item
        # 提取实体
        entities = (
            self._extract_entities(
                memory_item.content
            )
        )
        for entity in entities:
            self.entities[
                entity.entity_id
            ] = entity
        # 提取简单关系
        relations = (
            self._extract_relations(
                memory_item.content,
                entities
            )
        )
        self.relations.extend(
            relations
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
        for memory in self.memories.values():
            vector_score = (
                self._similarity(
                    query,
                    memory.content
                )
            )
            graph_score = (
                self._graph_score(
                    query,
                    memory
                )
            )
            importance = (
                memory.importance
            )
            base_relevance = (
                vector_score * 0.7+graph_score * 0.3
            )
            importance_weight = (
                0.8+importance * 0.4
            )
            combined_score = (
                base_relevance*importance_weight
            )
            if combined_score > 0:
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
    # 简单语义相似度
    # =========================
    def _similarity(
        self,
        query,
        content
    ):
        query = query.lower()
        content = content.lower()
        if query in content:
            return 1.0
        query_words = set(
            re.findall(
                r"\w+",
                query
            )
        )
        content_words = set(
            re.findall(
                r"\w+",
                content
            )
        )
        if not query_words:
            return 0.0
        intersection = (
            query_words & content_words
        )
        return (
            len(intersection)/len(query_words)
        )
    # =========================
    # 图关系搜索
    # =========================
    def _graph_score(
        self,
        query,
        memory
    ):
        query = query.lower()
        score = 0.0
        for relation in self.relations:
            if (
                query in relation.subject.lower()
                or
                query in relation.object.lower()
                or
                query in relation.relation.lower()
            ):
                if (
                    relation.subject
                    in memory.content
                    or
                    relation.object
                    in memory.content
                ):
                    score = max(
                        score,
                        1.0
                    )
        return score
    # =========================
    # 提取Entity
    # =========================
    def _extract_entities(
        self,
        content
    ):
        entities = []
        # 简单教学版本：
        # 找中文人名/英文技术词
        words = re.findall(
            r"[A-Za-z][A-Za-z0-9.+#-]*",
            content
        )
        for word in words:
            entity_id = word.lower()
            entities.append(
                Entity(
                    entity_id=entity_id,
                    name=word
                )
            )
        return entities
    # =========================
    # 提取Relation
    # =========================
    def _extract_relations(
        self,
        content,
        entities
    ):
        relations = []
        if len(entities) < 2:
            return relations
        for i in range(
            len(entities) - 1
        ):
            relations.append(
                Relation(
                    subject=entities[i].name,
                    relation="related_to",
                    object=entities[i + 1].name
                )
            )
        return relations
    # =========================
    # 清空
    # =========================
    def clear(self):
        self.memories.clear()
        self.entities.clear()
        self.relations.clear()
    # =========================
    # 数量
    # =========================
    def count(self):
        return len(self.memories)