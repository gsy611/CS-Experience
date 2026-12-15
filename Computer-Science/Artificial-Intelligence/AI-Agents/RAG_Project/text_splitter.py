import re
from typing import List, Dict
"""1.识别Markdown标题
   2.按照段落分割
   3.根据token数量组合成Chunk,并保留重叠部分"""
def is_cjk(ch: str) -> bool:
    code = ord(ch)

    return (
        0x4E00 <= code <= 0x9FFF
        or 0x3400 <= code <= 0x4DBF
        or 0x20000 <= code <= 0x2FA1F
    )


def approx_token_len(text: str) -> int:
    """近似估算中英文混合文本的 Token 数量"""

    cjk = sum(1 for ch in text if is_cjk(ch))

    non_cjk = len([
        word for word in text.split() if word
    ])

    return cjk + non_cjk


def split_paragraphs_with_headings(
    text: str
) -> List[Dict]:

    lines = text.splitlines()

    heading_stack = []
    paragraphs = []
    buffer = []

    char_pos = 0
    start_pos = 0

    def flush_buffer(end_pos):

        nonlocal buffer, start_pos

        content = "\n".join(buffer).strip()

        if content:

            paragraphs.append({
                "content": content,
                "heading_path": (
                    " > ".join(heading_stack)
                    if heading_stack else None
                ),
                "start": start_pos,
                "end": end_pos
            })

        buffer = []

    for line in lines:

        # 判断是否为 Markdown 标题
        match = re.match(
            r"^\s*(#{1,6})\s+(.+)$",
            line
        )

        if match:

            flush_buffer(char_pos)

            level = len(match.group(1))
            title = match.group(2).strip()

            heading_stack = heading_stack[:level - 1]

            heading_stack.append(title)

            char_pos += len(line) + 1
            start_pos = char_pos

            continue

        # 空行意味着当前段落结束
        if not line.strip():

            flush_buffer(char_pos)

            char_pos += len(line) + 1
            start_pos = char_pos

        else:

            if not buffer:
                start_pos = char_pos

            buffer.append(line)

            char_pos += len(line) + 1

    flush_buffer(char_pos)

    if not paragraphs and text.strip():

        paragraphs = [{
            "content": text.strip(),
            "heading_path": None,
            "start": 0,
            "end": len(text)
        }]

    return paragraphs


def chunk_paragraphs(
    paragraphs: List[Dict],
    chunk_tokens: int = 300,
    overlap_tokens: int = 50
) -> List[Dict]:

    chunks = []

    current = []
    current_tokens = 0

    def save_chunk(items):

        if not items:
            return

        content = "\n\n".join(
            item["content"] for item in items
        )

        heading_path = next(
            (
                item["heading_path"]
                for item in reversed(items)
                if item["heading_path"]
            ),
            None
        )

        chunks.append({
            "content": content,
            "start": items[0]["start"],
            "end": items[-1]["end"],
            "heading_path": heading_path
        })

    for paragraph in paragraphs:

        p_tokens = max(
            1,
            approx_token_len(paragraph["content"])
        )

        # 超长段落按字符进一步切分
        if p_tokens > chunk_tokens:

            words = paragraph["content"]
            size = max(1, chunk_tokens * 2)

            parts = [
                words[i:i + size]
                for i in range(0, len(words), size)
            ]

        else:
            parts = [paragraph["content"]]

        for part in parts:

            part_tokens = max(
                1,
                approx_token_len(part)
            )

            if (
                current
                and current_tokens + part_tokens > chunk_tokens
            ):

                save_chunk(current)

                # 保留尾部内容，实现 Chunk Overlap
                kept = []
                kept_tokens = 0

                for item in reversed(current):

                    t = approx_token_len(item["content"])

                    if kept_tokens + t > overlap_tokens:
                        break

                    kept.append(item)
                    kept_tokens += t

                current = list(reversed(kept))
                current_tokens = kept_tokens

            item = {
                **paragraph,
                "content": part
            }

            current.append(item)
            current_tokens += part_tokens

    save_chunk(current)

    return chunks


def split_markdown(
    text: str,
    chunk_tokens: int = 300,
    overlap_tokens: int = 50
) -> List[Dict]:

    paragraphs = split_paragraphs_with_headings(text)

    return chunk_paragraphs(
        paragraphs,
        chunk_tokens,
        overlap_tokens
    )
