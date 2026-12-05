import os
from typing import Optional
from tavily import TavilyClient
class MyAdvancedSearchTool:
    """
    自定义高级搜索工具
    支持多个搜索源：
    1. Tavily
    2. SerpApi

    优先使用 Tavily,失败时切换到 SerpApi。
    """
    def __init__(self):
        self.name = "my_advanced_search"
        self.description = (
            "智能搜索工具，支持多个搜索源，自动选择最佳结果"
        )
        # 保存可用的搜索源
        self.search_sources = []
        # 初始化 Tavily 客户端
        self.tavily_client = None
        self._setup_search_sources()
    # ======================================
    # 1. 初始化搜索源
    # ======================================

    def _setup_search_sources(self):
        """检查并初始化可用的搜索源"""
        # 检查 Tavily
        tavily_key = os.getenv("TAVILY_API_KEY")
        if tavily_key:
            try:
                self.tavily_client = TavilyClient(
                    api_key=tavily_key
                )
                self.search_sources.append("tavily")
                print("Tavily 搜索源已启用")
            except Exception as e:
                print(f"Tavily 初始化失败: {e}")
        # 检查 SerpApi
        serpapi_key = os.getenv("SERPAPI_API_KEY")
        if serpapi_key:
            try:
                import serpapi
                self.search_sources.append("serpapi")
                print("SerpApi 搜索源已启用")
            except ImportError:
                print("SerpApi 库未安装")
        # 显示可用搜索源
        if self.search_sources:
            print(
                f"可用搜索源: {', '.join(self.search_sources)}"
            )
        else:
            print("没有可用的搜索源，请配置 API Key")

    # ======================================
    # 2. 执行智能搜索
    # ======================================

    def search(self, query: str) -> str:
        """执行智能搜索"""
        # 检查查询内容
        if not query or not query.strip():
            return "错误：搜索查询不能为空"
        # 检查搜索源
        if not self.search_sources:
            return (
                "没有可用的搜索源。\n"
                "请配置 TAVILY_API_KEY 或 SERPAPI_API_KEY。"
            )
        print(f"开始智能搜索: {query}")
        # 按照优先级依次尝试搜索源
        for source in self.search_sources:
            try:
                if source == "tavily":
                    result = self._search_with_tavily(query)
                    if result:
                        return (
                            "Tavily AI 搜索结果:\n\n"
                            + result
                        )
                elif source == "serpapi":
                    result = self._search_with_serpapi(query)
                    if result:
                        return (
                            "SerpApi Google 搜索结果:\n\n"
                            + result
                        )
            except Exception as e:
                print(f"{source} 搜索失败: {e}")
                print(" 尝试切换到下一个搜索源...")
        return (
            "所有搜索源都失败了，"
            "请检查网络连接和 API Key 配置。"
        )
    # ======================================
    # 3. Tavily 搜索
    # ======================================

    def _search_with_tavily(self, query: str) -> str:
        """使用 Tavily 搜索"""
        response = self.tavily_client.search(
            query=query,
            search_depth="basic",
            include_answer=True,
            max_results=3
        )
        result = ""
        # 获取 AI 直接答案
        answer = response.get("answer")
        if answer:
            result += f"AI 直接答案:\n{answer}\n\n"
        # 获取搜索结果
        result += "相关网页结果:\n"
        items = response.get("results", [])
        if not items:
            return ""
        for i, item in enumerate(items[:3], 1):
            result += f"\n[{i}] {item.get('title', '')}\n"
            result += (
                f"内容: {item.get('content', '')[:200]}...\n"
            )
            result += (
                f"来源: {item.get('url', '')}\n"
            )
        return result

    # ======================================
    # 4. SerpApi 搜索
    # ======================================
    def _search_with_serpapi(self, query: str) -> str:
        """使用 SerpApi 搜索 Google"""
        import serpapi
        search = serpapi.GoogleSearch({
            "q": query,
            "api_key": os.getenv("SERPAPI_API_KEY"),
            "num": 3
        })
        response = search.get_dict()
        result = "Google 搜索结果:\n"
        organic_results = response.get(
            "organic_results", []
        )
        if not organic_results:
            return ""
        for i, item in enumerate(organic_results[:3], 1):
            result += f"\n[{i}] {item.get('title', '')}\n"
            result += (
                f"摘要: {item.get('snippet', '')}\n"
            )
            result += (
                f"来源: {item.get('link', '')}\n"
            )
        return result
