
import ast
import operator
from typing import List, Dict, Any
from tools import Tool, ToolParameter, ToolRegistry


# ==========================================
# 1. 创建具体工具：Calculator
# ==========================================

class Calculator(Tool):
    def __init__(self):
        super().__init__(
            name="calculator",
            description="执行简单的数学计算"
        )

    def get_parameters(self) -> List[ToolParameter]:
        return [
            ToolParameter(
                name="expression",
                type="string",
                description="需要计算的数学表达式",
                required=True
            )
        ]

    def run(self, parameters: Dict[str, Any]) -> str:
        expression = parameters["expression"]
        operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv
        }

        def calculate(node):
            if isinstance(node, ast.Expression):
                return calculate(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value
            if isinstance(node, ast.BinOp) and type(node.op) in operators:
                return operators[type(node.op)](
                    calculate(node.left),
                    calculate(node.right)
                )
            raise ValueError("不支持的数学表达式")
        try:
            tree = ast.parse(expression, mode="eval")
            result = calculate(tree)
            return str(result)
        except Exception as e:
            return f"计算失败：{e}"


# ==========================================
# 2. 测试工具系统
# ==========================================

if __name__ == "__main__":
    # 创建工具注册表
    registry = ToolRegistry()
    # 创建 Calculator
    calculator = Calculator()
    # 注册工具
    registry.register_tool(calculator)
    # 查看工具描述
    print("\n===== Available Tools =====")
    print(registry.get_tools_description())
    # 执行工具
    print("\n===== Execute Tool =====")
    result = registry.execute_tool(
        name="calculator",
        parameters={
            "expression": "10 + 20 * 3"
        }
    )
    print("Result:", result)
    # 查看 OpenAI Schema
    print("\n===== OpenAI Schema =====")
    print(registry.to_openai_schema())
