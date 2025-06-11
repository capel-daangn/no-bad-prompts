from app.state import AgentState, InputState, ExecutorState
from langgraph.graph import StateGraph, START, END
from app.node import (
    analyzer,
    router,
    planner,
    ask_for_more_info,
    evaluator,
    executor,
    create_persona_group,
    persona_router,
)

persona_builder = StateGraph(state_schema=ExecutorState, output=AgentState)
persona_builder.add_node(executor)
persona_builder.add_edge(START, "executor")
persona_builder.add_edge("executor", END)


builder = StateGraph(state_schema=AgentState, input=InputState)
builder.add_node(analyzer)
builder.add_node(ask_for_more_info)
builder.add_node(planner)
builder.add_node(create_persona_group)
builder.add_node("executor_persona", persona_builder.compile())
builder.add_node(evaluator)

builder.add_edge(START, "analyzer")
builder.add_conditional_edges("analyzer", router)
builder.add_edge("planner", "create_persona_group")
builder.add_conditional_edges(
    "create_persona_group", persona_router, ["executor_persona"]
)
builder.add_edge("executor_persona", "evaluator")
builder.add_edge("evaluator", END)
builder.add_edge("ask_for_more_info", "__end__")

graph = builder.compile()
