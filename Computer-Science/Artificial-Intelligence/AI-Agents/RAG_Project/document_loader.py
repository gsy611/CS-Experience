
import os
from markitdown import MarkItDown
"""将不同格式的文件统一转换成Markdown"""
class DocumentLoader:
    def __init__(self):
        self.md = MarkItDown()

    def convert_to_markdown(self, path: str) -> str:
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        try:
            result = self.md.convert(path)
            markdown_text = result.text_content
            if not markdown_text or not markdown_text.strip():
                raise ValueError("Document is empty")
            return markdown_text
        except Exception as e:
            raise RuntimeError(
                f"Document conversion failed: {e}"
            )
