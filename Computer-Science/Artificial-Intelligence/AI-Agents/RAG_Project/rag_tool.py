
from document_loader import DocumentLoader
from text_splitter import split_markdown
from embedding import TextEmbedder
from vector_store import VectorStore
from llm import RAGLLM


class RAGTool:

    def __init__(
        self,
        knowledge_base_path="./knowledge_base",
        collection_name="rag_knowledge_base",
        rag_namespace="default"
    ):

        self.knowledge_base_path = knowledge_base_path
        self.rag_namespace = rag_namespace

        # 初始化文档解析器
        self.loader = DocumentLoader()

        # 初始化 Embedding 模型
        self.embedder = TextEmbedder()

        # 初始化向量数据库
        self.store = VectorStore(
            collection_name=collection_name,
            dimension=self.embedder.get_dimension()
        )

        # 初始化 LLM
        self.llm = RAGLLM()

    def add_document(self, path):

        print(f"\n[RAG] Loading document: {path}")

        # Step 1: 文档解析
        markdown_text = self.loader.convert_to_markdown(path)

        # Step 2: 文本分块
        chunks = split_markdown(
            markdown_text,
            chunk_tokens=300,
            overlap_tokens=50
        )

        if not chunks:
            print("[RAG] No chunks found")
            return

        print(f"[RAG] Total chunks: {len(chunks)}")

        # Step 3: 文本向量化
        texts = [
            chunk["content"] for chunk in chunks
        ]

        vectors = self.embedder.encode(texts)

        # Step 4: 存储到 Qdrant
        self.store.add(
            chunks,
            vectors,
            namespace=self.rag_namespace
        )

        print("[RAG] Document indexed successfully!")

    def search(self, question, top_k=3):

        # 将用户问题转换为向量
        query_vector = self.embedder.encode(
            [question]
        )[0]

        # 从 Qdrant 检索相关内容
        results = self.store.search(
            query_vector,
            top_k=top_k,
            namespace=self.rag_namespace
        )

        return results

    def ask(self, question):

        print("\n[RAG] Searching knowledge base...")

        # Step 1: 检索
        contexts = self.search(question)

        if not contexts:
            return "知识库中没有找到相关资料。"

        print(f"[RAG] Retrieved {len(contexts)} chunks")

        # Step 2: LLM 生成答案
        answer = self.llm.generate(
            question,
            contexts
        )

        return answer
