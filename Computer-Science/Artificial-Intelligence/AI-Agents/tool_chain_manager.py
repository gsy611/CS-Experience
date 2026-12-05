
# tool_chain_manager.py

from typing import List, Dict, Any, Optional

from tools import ToolRegistry


class ToolChain:
    """工具链 - 支持多个工具的顺序执行"""

    def __init__(self, name: str, description: str):

        self.name = name
        self.description = description

        # 保存工具链中的执行步骤
        self.steps: List[Dict[str, Any]] = []

    # ======================================
    # 添加执行步骤
    # ======================================

    def add_step(
        self,
        tool_name: str,
        input_template: str,
        output_key: str = None
    ):
        """添加工具执行步骤"""

        self.steps.append({

            "tool_name": tool_name,

            "input_template": input_template,

            "output_key": output_key or f"step_{len(self.steps)}_result"

        })

    # ======================================
    # 执行整个工具链
    # ======================================

    def execute(
        self,
        registry: ToolRegistry,
        initial_input: str,
        context: Optional[Dict[str, Any]] = None
    ) -> str:
        """执行工具链"""

        # 创建上下文，保存每一步的输入和输出
        context = dict(context or {})

        # 保存用户最初的输入
        context["input"] = initial_input

        if not self.steps:
            return "工具链没有任何执行步骤"

        print(f"开始执行工具链: {self.name}")

        # 按照顺序执行每一个步骤
        for i, step in enumerate(self.steps, 1):

            tool_name = step["tool_name"]

            input_template = step["input_template"]

            output_key = step["output_key"]

            # --------------------------------
            # 1. 替换模板中的变量
            # --------------------------------

            try:

                tool_input = input_template.format(**context)

            except KeyError as e:

                return (
                    f"工具链执行失败："
                    f"模板变量 {e} 未找到"
                )

            print(
                f"\n步骤 {i}: 使用 {tool_name} "
                f"处理 '{tool_input[:50]}'"
            )

            # --------------------------------
            # 2. 执行工具
            # --------------------------------

            try:

                result = registry.execute_tool(
                    tool_name,
                    tool_input
                )

            except Exception as e:

                return (
                    f"工具 {tool_name} 执行失败：{e}"
                )

            # --------------------------------
            # 3. 保存执行结果
            # --------------------------------

            context[output_key] = result

            print(
                f"步骤 {i} 完成，"
                f"结果长度: {len(result)} 字符"
            )

        # 返回最后一步的结果
        last_output_key = self.steps[-1]["output_key"]

        final_result = context[last_output_key]

        print(f"\n工具链 '{self.name}' 执行完成")

        return final_result


# ==========================================
# ToolChainManager：工具链管理器
# ==========================================

class ToolChainManager:
    """工具链管理器"""

    def __init__(self, registry: ToolRegistry):

        self.registry = registry

        # 保存所有注册的工具链
        self.chains: Dict[str, ToolChain] = {}

    # 注册工具链
    def register_chain(self, chain: ToolChain):

        self.chains[chain.name] = chain

        print(f"工具链 '{chain.name}' 已注册")

    # 执行指定工具链
    def execute_chain(
        self,
        chain_name: str,
        input_data: str,
        context: Optional[Dict[str, Any]] = None
    ) -> str:

        if chain_name not in self.chains:

            return f"工具链 '{chain_name}' 不存在"

        chain = self.chains[chain_name]

        return chain.execute(
            self.registry,
            input_data,
            context
        )

    # 列出所有工具链
    def list_chains(self) -> List[str]:

        return list(self.chains.keys())
