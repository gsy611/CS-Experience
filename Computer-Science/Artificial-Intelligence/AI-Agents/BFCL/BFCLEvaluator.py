
import ast
import json
import re
from typing import List, Dict, Any


class BFCLEvaluator:
    """BFCL 评估执行器"""

    def __init__(self, dataset):
        self.dataset = dataset

    def evaluate(
        self,
        agent: Any,
        max_samples: Optional[int] = None
    ) -> Dict[str, Any]:

        results = []

        # 限制测试数量
        samples = (
            self.dataset[:max_samples]
            if max_samples is not None
            else self.dataset
        )

        for item in samples:

            # 1. 构造提示词
            prompt = self._build_prompt(item)

            # 2. 调用智能体
            response = agent.run(prompt)

            # 3. 提取函数调用
            predicted_calls = self._extract_function_calls(
                response
            )

            # 4. 获取标准答案
            ground_truth = item["ground_truth"]

            # 5. AST 匹配
            is_correct = self._compare_calls(
                predicted_calls,
                ground_truth
            )

            results.append({
                "id": item["id"],
                "category": item.get("category", "unknown"),
                "prediction": predicted_calls,
                "ground_truth": ground_truth,
                "is_correct": is_correct
            })

        return {
            "results": results,
            "total_samples": len(results),
            "correct_samples": sum(
                r["is_correct"] for r in results
            )
        }

    def _build_prompt(self, item: Dict[str, Any]) -> str:
        """构造 Agent 的提示词"""

        question = item["question"]

        functions = item["functions"]

        return f"""
You are an intelligent assistant capable of calling tools.

Available functions:
{json.dumps(functions, ensure_ascii=False, indent=2)}

User question:
{question}

Please select the appropriate function and provide its arguments.

Return your answer in JSON format:
{{
    "name": "function_name",
    "arguments": {{
        "parameter": "value"
    }}
}}
"""

    def _extract_function_calls(
        self,
        response: str
    ) -> List[Dict[str, Any]]:
        """从 Agent 响应中提取函数调用"""

        calls = []

        # 兼容 Agent 返回字符串以外的情况
        if not isinstance(response, str):
            response = str(response)

        # 1. 尝试解析完整 JSON
        try:
            data = json.loads(response.strip())

            if isinstance(data, dict) and "name" in data:
                calls.append(data)

            elif isinstance(data, list):
                calls.extend(
                    x for x in data
                    if isinstance(x, dict) and "name" in x
                )

        except json.JSONDecodeError:
            pass

        # 2. 尝试提取 JSON 代码块
        if not calls:
            blocks = re.findall(
                r"```(?:json)?\s*(.*?)```",
                response,
                re.DOTALL
            )

            for block in blocks:
                try:
                    data = json.loads(block.strip())

                    if isinstance(data, dict) and "name" in data:
                        calls.append(data)

                    elif isinstance(data, list):
                        calls.extend(
                            x for x in data
                            if isinstance(x, dict)
                            and "name" in x
                        )

                except json.JSONDecodeError:
                    continue

        # 3. 尝试提取 Python 函数调用
        if not calls:
            code_blocks = re.findall(
                r"```(?:python)?\s*(.*?)```",
                response,
                re.DOTALL
            )

            for code in code_blocks:
                calls.extend(self._parse_python_calls(code))

        # 4. 尝试解析纯文本 Python 函数调用
        if not calls:
            calls.extend(self._parse_python_calls(response))

        return calls

    def _parse_python_calls(
        self,
        code: str
    ) -> List[Dict[str, Any]]:
        """使用 Python AST 解析函数调用"""

        calls = []

        try:
            tree = ast.parse(code)

            for node in ast.walk(tree):

                if not isinstance(node, ast.Call):
                    continue

                # 暂时只支持简单函数名
                if not isinstance(node.func, ast.Name):
                    continue

                arguments = {}

                # 处理关键字参数
                for keyword in node.keywords:
                    if keyword.arg is not None:
                        try:
                            arguments[keyword.arg] = (
                                ast.literal_eval(keyword.value)
                            )
                        except (ValueError, TypeError):
                            arguments[keyword.arg] = ast.unparse(
                                keyword.value
                            )

                # 处理位置参数
                for index, arg in enumerate(node.args):
                    try:
                        arguments[f"arg{index}"] = ast.literal_eval(arg)
                    except (ValueError, TypeError):
                        arguments[f"arg{index}"] = ast.unparse(arg)

                calls.append({
                    "name": node.func.id,
                    "arguments": arguments
                })

        except SyntaxError:
            pass

        return calls

    def _compare_calls(
        self,
        predicted: List[Dict[str, Any]],
        ground_truth: List[Dict[str, Any]]
    ) -> bool:
        """比较预测调用和标准答案"""

        if len(predicted) != len(ground_truth):
            return False

        # 一对一匹配，不要求调用顺序相同
        unmatched = list(ground_truth)

        for pred in predicted:

            matched_index = None

            for i, true in enumerate(unmatched):

                if self._ast_match(pred, true):
                    matched_index = i
                    break

            if matched_index is None:
                return False

            unmatched.pop(matched_index)

        return True

    def _ast_match(
        self,
        pred_call: Dict[str, Any],
        true_call: Dict[str, Any]
    ) -> bool:
        """AST 匹配"""

        # 函数名必须相同
        if pred_call.get("name") != true_call.get("name"):
            return False

        pred_args = self._args_to_ast(
            pred_call.get("arguments", {})
        )

        true_args = self._args_to_ast(
            true_call.get("arguments", {})
        )

        return ast.dump(pred_args) == ast.dump(true_args)

    def _args_to_ast(
        self,
        args: Dict[str, Any]
    ) -> ast.AST:
        """把参数字典转换成 AST 节点"""

        # 排序，忽略关键字参数顺序
        sorted_args = sorted(args.items())

        keywords = []

        for key, value in sorted_args:

            # repr 将 Python 对象转换为对应的字面量表示
            value_node = ast.parse(
                repr(value),
                mode="eval"
            ).body

            keywords.append(
                ast.keyword(
                    arg=key,
                    value=value_node
                )
            )

        return ast.Call(
            func=ast.Name(
                id="func",
                ctx=ast.Load()
            ),
            args=[],
            keywords=keywords
        )
