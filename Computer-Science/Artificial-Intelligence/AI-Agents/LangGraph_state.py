from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
class SearchState(TypedDict):
    # 消息历史
    messages: Annotated[list, add_messages]
    # 用户原始问题
    user_query: str
    # 优化后的搜索关键词
    search_query: str
    # 搜索结果
    search_results: str
    # 最终答案
    final_answer: str
    # 当前步骤
    step: str