"""让 LLM 根据这些内容生成答案"""
import os
from openai import OpenAI
from dotenv import load_dotenv
class RAGLLM:

    def __init__(self):

        load_dotenv()

        self.client = OpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com"
        )

    def generate(self, question, contexts):

        context_text = "\n\n".join(
            item["content"] for item in contexts
        )

        prompt = f"""
你是一个知识库问答助手。

请根据以下参考资料回答用户问题。

如果参考资料没有提供相关信息，
请明确说明无法从知识库中找到答案。
不要编造信息。

参考资料：
{context_text}

用户问题：
{question}
"""

        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {
                    "role": "system",
                    "content": "你是一个严谨的RAG问答助手。"
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content
