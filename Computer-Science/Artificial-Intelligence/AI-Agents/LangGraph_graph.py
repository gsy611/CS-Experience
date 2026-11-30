from langgraph.graph import (
    StateGraph,#创建一个基于 State（状态）的工作流图
    START,
    END
)
from langgraph.checkpoint.memory import (#保存 LangGraph 执行过程中的状态（State），方便后续恢复和继续执行。
    InMemorySaver#把检查点保存在内存中
)
from LangGraph_state import SearchState
from LangGraph_nodes import (
    understand_query_node,
    tavily_search_node,
    generate_answer_node
)
def create_search_graph():
    workflow = StateGraph(#创建一个以 SearchState 为状态结构的工作流。
        SearchState
    )
    # 添加节点
    workflow.add_node(
        "understand",
        understand_query_node
    )
    workflow.add_node(
        "search",
        tavily_search_node
    )
    workflow.add_node(
        "answer",
        generate_answer_node
    )
    # 设置流程
    workflow.add_edge(
        START,
        "understand"
    )
    workflow.add_edge(
        "understand",
        "search"
    )
    workflow.add_edge(
        "search",
        "answer"
    )
    workflow.add_edge(
        "answer",
        END
    )
    memory = InMemorySaver()#创建内存保护器
    app = workflow.compile(#将已经构建好的工作流编译成可以执行的 LangGraph 应用
        checkpointer=memory
    )
    return app