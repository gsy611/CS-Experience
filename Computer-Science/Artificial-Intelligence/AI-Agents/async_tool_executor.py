
# async_tool_executor.py

import asyncio
import concurrent.futures

from typing import Dict, Any, List

from tools import ToolRegistry


class AsyncToolExecutor:
    """异步工具执行器"""

    def __init__(
        self,
        registry: ToolRegistry,
        max_workers: int = 4
    ):

        self.registry = registry

        # 创建线程池
        self.executor = concurrent.futures.ThreadPoolExecutor(
            max_workers=max_workers
        )

    # ======================================
    # 异步执行单个工具
    # ======================================

    async def execute_tool_async(
        self,
        tool_name: str,
        input_data: str
    ) -> str:

        # 获取当前事件循环
        loop = asyncio.get_running_loop()

        # 在线程池中执行同步工具
        def _execute():

            return self.registry.execute_tool(
                tool_name,
                input_data
            )

        # 等待线程池返回结果
        result = await loop.run_in_executor(
            self.executor,
            _execute
        )

        return result

    # ======================================
    # 并行执行多个工具
    # ======================================

    async def execute_tools_parallel(
        self,
        tasks: List[Dict[str, str]]
    ) -> List[str]:

        print(
            f"开始并行执行 {len(tasks)} 个工具任务"
        )

        # 创建异步任务
        async_tasks = []

        for task in tasks:

            tool_name = task["tool_name"]

            input_data = task["input_data"]

            async_task = self.execute_tool_async(
                tool_name,
                input_data
            )

            async_tasks.append(async_task)

        # 并发执行并等待所有结果
        results = await asyncio.gather(*async_tasks)

        print("所有工具任务执行完成")

        return results

    # ======================================
    # 关闭线程池
    # ======================================

    def close(self):

        self.executor.shutdown(wait=True)

    # 支持 with 语句管理资源
    def __enter__(self):

        return self

    def __exit__(self, exc_type, exc_value, traceback):

        self.close()
