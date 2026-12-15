
import os

from rag_tool import RAGTool


def main():

    # 创建 RAG 系统
    rag = RAGTool(
        knowledge_base_path="./knowledge_base",
        collection_name="rag_knowledge_base",
        rag_namespace="default"
    )

    # 读取知识库目录中的文档
    knowledge_path = "./knowledge_base"

    for filename in os.listdir(knowledge_path):

        file_path = os.path.join(
            knowledge_path,
            filename
        )

        if os.path.isfile(file_path):

            try:
                rag.add_document(file_path)

            except Exception as e:
                print(f"[ERROR] {filename}: {e}")

    print("\n========== RAG System Ready ==========")

    # 用户问答循环
    while True:

        question = input("\n请输入问题（输入 exit 退出）：")

        if question.lower() == "exit":
            break

        answer = rag.ask(question)

        print("\n========== Answer ==========")
        print(answer)


if __name__ == "__main__":
    main()
