import os#读取环境变量
from dotenv import load_dotenv#加载环境变量
from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    SystemMessage,#给模型提供系统指令
    AIMessage#由AI产生的消息
)
from tavily import TavilyClient#Tavily是负责互联网搜索的工具
load_dotenv()
# 初始化模型，创建LLM
llm = ChatOpenAI(
    model=os.getenv(
        "LLM_MODEL_ID"
    ),
    api_key=os.getenv(
        "LLM_API_KEY"
    ),
    base_url=os.getenv(
        "LLM_BASE_URL"
    ),
    temperature=0.7
)
# 初始化Tavily客户端
tavily_client = TavilyClient(
    api_key=os.getenv(
        "TAVILY_API_KEY"
    )
)
# =========================
# 节点1
# 理解用户问题
# =========================
def understand_query_node(state):
    user_message = state["messages"][-1].content#从state中取出用户最后发送的问题
    prompt = f"""
分析用户问题:
{user_message}
请完成:
1. 总结用户需求
2. 生成搜索关键词
格式:
理解:
xxx
搜索词:
xxx
"""
    response = llm.invoke(#调用LLM
        [
            SystemMessage(
                content=prompt
            )
        ]
    )
    text = response.content
    search_query = user_message#如果后面没有成功解析 LLM 给出的“搜索词”，那么就直接使用原始用户问题进行搜索
    if "搜索词:" in text:
        search_query = (
            text.split("搜索词:")[1]
            .strip()
        )#strip是删除前后的空格和换行
    return {
        "user_query": text,
        "search_query": search_query,
        "step": "understood",#可以把它看作一个状态标记
        "messages":[
            AIMessage(
                content=f"准备搜索:{search_query}"
            )
        ]
    }
# =========================
# 节点2
# 搜索，调用API进行互联网搜索
# =========================
def tavily_search_node(state):
    query = state["search_query"]
    try:
        print(
            "搜索:",
            query
        )
        result = tavily_client.search(
            query=query,
            max_results=5
        )
        search_results = str(result)
        return {
            "search_results":
            search_results,
            "step":"searched",
            "messages":[
                AIMessage(
                    content="搜索完成"
                )
            ]
        }
    except Exception as e:
        return {
            "search_results":
            str(e),
            "step":"search_failed",
            "messages":[
                AIMessage(
                    content="搜索失败"
                )
            ]
        }
# =========================
# 节点3
# 生成答案
# =========================
def generate_answer_node(state):
    if state["step"] == "search_failed":
        prompt = f"""
请回答用户问题:
{state["user_query"]}
"""
    else:
        prompt = f"""
根据搜索结果回答问题。
问题:
{state["user_query"]}
搜索结果:
{state["search_results"]}
"""
    response = llm.invoke(
        [
            SystemMessage(
                content=prompt
            )
        ]
    )
    return {
        "final_answer":response.content,
        "step":"completed",
        "messages":[
            AIMessage(
                content=response.content
            )
        ]
    }