
from collections import defaultdict


class BFCLMetrics:
    """BFCL 指标计算器"""

    def compute_metrics(
        self,
        results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        return {
            "accuracy": self._compute_accuracy(results),

            "ast_match_rate": self._compute_ast_match_rate(
                results
            ),

            "parameter_accuracy": self._compute_parameter_accuracy(
                results
            ),

            "f1_score": self._compute_f1_score(results),

            "category_statistics": self._compute_category_stats(
                results
            )
        }

    def _compute_accuracy(self, results):
        """计算准确率"""

        if not results:
            return 0.0

        correct = sum(
            r["is_correct"] for r in results
        )

        return correct / len(results)

    def _compute_ast_match_rate(self, results):
        """计算 AST 匹配率"""

        # 这里与 Accuracy 使用相同的样本级完全匹配标准
        return self._compute_accuracy(results)

    def _compute_parameter_accuracy(self, results):
        """计算参数准确率"""

        total = 0
        correct = 0

        for result in results:

            predictions = result["prediction"]
            truths = result["ground_truth"]

            for true in truths:

                total += len(true.get("arguments", {}))

                # 找到相同函数名的预测
                candidates = [
                    p for p in predictions
                    if p.get("name") == true.get("name")
                ]

                if not candidates:
                    continue

                pred = candidates[0]

                pred_args = pred.get("arguments", {})
                true_args = true.get("arguments", {})

                for key, value in true_args.items():

                    if key in pred_args:
                        if pred_args[key] == value:
                            correct += 1

        if total == 0:
            return 0.0

        return correct / total

    def _compute_f1_score(self, results):
        """计算函数调用级别的 Precision、Recall 和 F1"""

        tp = 0
        fp = 0
        fn = 0

        for result in results:

            predictions = result["prediction"]
            truths = result["ground_truth"]

            unmatched = list(truths)

            for pred in predictions:

                matched_index = None

                for i, true in enumerate(unmatched):

                    if (
                        pred.get("name") == true.get("name")
                        and pred.get("arguments", {})
                        == true.get("arguments", {})
                    ):
                        matched_index = i
                        break

                if matched_index is not None:
                    tp += 1
                    unmatched.pop(matched_index)
                else:
                    fp += 1

            fn += len(unmatched)

        precision = tp / (tp + fp) if tp + fp else 0.0

        recall = tp / (tp + fn) if tp + fn else 0.0

        if precision + recall == 0:
            return 0.0

        return 2 * precision * recall / (precision + recall)

    def _compute_category_stats(self, results):
        """按类别统计"""

        categories = defaultdict(list)

        for result in results:

            category = result.get(
                "category", "unknown"
            )

            categories[category].append(result)

        stats = {}

        for category, items in categories.items():

            correct = sum(
                r["is_correct"] for r in items
            )

            stats[category] = {
                "total": len(items),
                "correct": correct,
                "accuracy": correct / len(items)
            }

        return stats
