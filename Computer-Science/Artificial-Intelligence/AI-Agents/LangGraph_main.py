from LangGraph_graph import create_search_graph
from langchain_core.messages import HumanMessage
app = create_search_graph()
question = input(
    "请输入问题:"
)
inputs = {
    "messages":[
        HumanMessage(
            content=question
        )
    ],
    "user_query":"",
    "search_query":"",
    "search_results":"",
    "final_answer":"",
    "step":""
}
for event in app.stream(inputs):
    print("\n==========")
    print(event)
print("\n最终答案:")
print(
    event["answer"]["final_answer"]
)