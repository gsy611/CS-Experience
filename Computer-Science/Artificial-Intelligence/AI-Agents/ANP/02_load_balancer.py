
"""
负载均衡系统

功能：
1. 创建服务发现中心
2. 注册五个 API 服务器
3. 查找所有 API 服务
4. 选择负载最低的服务器
5. 模拟请求分配和负载更新
"""

from hello_agents.protocols import (
    ANPDiscovery,
    register_service
)

import random


# ============================================================
# 1. 创建服务发现中心
# ============================================================

discovery = ANPDiscovery()


# ============================================================
# 2. 注册五个 API 服务器
# ============================================================

for i in range(5):

    # 为每个服务器生成随机负载
    load = round(
        random.uniform(0.1, 0.9),
        2
    )

    register_service(

        discovery=discovery,

        service_id=f"api_server_{i}",

        service_name=f"API服务器{i}",

        service_type="api",

        capabilities=["rest_api"],

        endpoint=f"http://api{i}:8000",

        metadata={
            "load": load
        }
    )


# 显示注册结果
print("=" * 60)

print("API服务器注册完成")

print(f"服务器数量：{len(discovery.list_all_services())}")

print("=" * 60)


# ============================================================
# 3. 定义负载均衡函数
# ============================================================

def get_best_server():

    """
    选择当前负载最低的 API 服务器
    """

    # 查找所有 API 类型的服务
    servers = discovery.discover_services(
        service_type="api"
    )

    # 如果没有服务器，返回 None
    if not servers:

        return None

    # 选择负载最低的服务器
    best = min(
        servers,
        key=lambda s: s.metadata.get("load", 1.0)
    )

    return best


# ============================================================
# 4. 模拟请求分配
# ============================================================

if __name__ == "__main__":

    for i in range(10):

        # 获取负载最低的服务器
        server = get_best_server()

        if server is None:

            print("没有可用服务器")

            break

        # 输出请求分配结果
        print(
            f"请求 {i + 1} -> "
            f"{server.service_name} "
            f"(负载：{server.metadata['load']:.2f})"
        )

        # 模拟处理请求后负载增加
        server.metadata["load"] = round(
            min(
                server.metadata["load"] + 0.1,
                1.0
            ),
            2
        )
