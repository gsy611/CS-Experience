from typing import Dict, Any, Callable
from .tool import Tool
class ToolRegistry:
    """HelloAgents 工具注册表"""
    def __init__(self):
        # 存储 Tool 对象
        self._tools: dict[str, Tool] = {}
        # 存储直接注册的函数
        self._functions: dict[str, dict[str, Any]] = {}
    # 注册 Tool 对象
    def register_tool(self, tool: Tool):
        if tool.name in self._tools:
            print(f"工具 '{tool.name}' 已存在，将被覆盖。")
        self._tools[tool.name] = tool
        print(f"工具 '{tool.name}' 已注册。")
    # 直接注册函数
    def register_function(
        self,
        name: str,
        description: str,
        func: Callable[[str], str]
    ):
        if name in self._functions:
            print(f"工具 '{name}' 已存在，将被覆盖。")
        self._functions[name] = {
            "description": description,
            "func": func
        }
        print(f"工具 '{name}' 已注册。")
    # 获取所有工具描述
    def get_tools_description(self) -> str:
        descriptions = []
        for tool in self._tools.values():
            descriptions.append(
                f"- {tool.name}: {tool.description}"
            )
        for name, info in self._functions.items():
            descriptions.append(
                f"- {name}: {info['description']}"
            )
        return (
            "\n".join(descriptions)
            if descriptions
            else "暂无可用工具"
        )
    # 获取指定 Tool 对象
    def get_tool(self, name: str):
        return self._tools.get(name)
    # 执行工具
    def execute_tool(
        self,
        name: str,
        parameters: Dict[str, Any]
    ) -> str:
        if name in self._tools:
            return self._tools[name].run(parameters)
        if name in self._functions:
            func = self._functions[name]["func"]
            return func(parameters.get("input", ""))
        return f"错误：找不到工具 '{name}'"
    # 转换成 OpenAI Schema
    def to_openai_schema(self) -> list[Dict[str, Any]]:
        schemas = []
        for tool in self._tools.values():
            schemas.append(tool.to_openai_schema())
        return schemas
