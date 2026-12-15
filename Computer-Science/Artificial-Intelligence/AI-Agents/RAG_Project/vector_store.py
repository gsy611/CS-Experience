"""保存向量，方便以后检索"""
import uuid
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
    Filter,
    FieldCondition,
    MatchValue
)
class VectorStore:

    def __init__(
        self,
        path="./qdrant_data",
        collection_name="rag_knowledge_base",
        dimension=384
    ):

        self.client = QdrantClient(path=path)

        self.collection_name = collection_name

        if not self.client.collection_exists(
            collection_name
        ):

            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(
                    size=dimension,
                    distance=Distance.COSINE
                )
            )

    def add(self, chunks, vectors, namespace="default"):

        points = []

        for chunk, vector in zip(chunks, vectors):

            points.append(
                PointStruct(
                    id=str(uuid.uuid4()),
                    vector=vector,
                    payload={
                        "content": chunk["content"],
                        "heading_path": chunk["heading_path"],
                        "start": chunk["start"],
                        "end": chunk["end"],
                        "namespace": namespace
                    }
                )
            )

        if points:
            self.client.upsert(
                collection_name=self.collection_name,
                points=points
            )

    def search(
        self,
        query_vector,
        top_k=3,
        namespace="default"
    ):

        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            query_filter=Filter(
                must=[
                    FieldCondition(
                        key="namespace",
                        match=MatchValue(value=namespace)
                    )
                ]
            ),
            limit=top_k,
            with_payload=True
        )

        return [
            {
                "content": point.payload["content"],
                "heading_path": point.payload.get("heading_path"),
                "score": point.score
            }
            for point in results.points
        ]
