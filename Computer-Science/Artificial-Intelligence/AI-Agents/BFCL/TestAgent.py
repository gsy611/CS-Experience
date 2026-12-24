class TestAgent:
    """模拟一个简单的 Agent"""

    def run(self, prompt: str) -> str:

        return json.dumps({
            "name": "get_weather",
            "arguments": {
                "city": "London"
            }
        })