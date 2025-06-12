from app.state import AgentState, ExecutorState, InputState, HumanFeedbackState
from langgraph.graph import StateGraph, START, END
from app.node import (
    planner,
    evaluator,
    executor,
    create_persona_group,
    persona_router,
    rewriter,
    rewriter_human_feedback,
    rewriter_human_feedback_router,
    evaluator_router,
    evaluator_analyzer,
)

persona_builder = StateGraph(
    state_schema=ExecutorState, input=ExecutorState, output=AgentState
)
persona_builder.add_node(executor)
persona_builder.add_edge(START, "executor")
persona_builder.add_edge("executor", END)


eval_builder = StateGraph(state_schema=AgentState, input=InputState, output=AgentState)
eval_builder.add_node(planner)
eval_builder.add_node(create_persona_group)
eval_builder.add_node("executor_persona", persona_builder.compile())
eval_builder.add_node(evaluator)


eval_builder.add_edge(START, "planner")
eval_builder.add_edge("planner", "create_persona_group")
eval_builder.add_conditional_edges(
    "create_persona_group", persona_router, ["executor_persona"]
)
eval_builder.add_edge("executor_persona", "evaluator")
eval_builder.add_edge("evaluator", END)


rewriter_builder = StateGraph(
    state_schema=AgentState, input=InputState, output=AgentState
)
rewriter_builder.add_node("eval_graph", eval_builder.compile())
rewriter_builder.add_node(evaluator_analyzer)
rewriter_builder.add_node(rewriter)
rewriter_builder.add_node(rewriter_human_feedback, input=HumanFeedbackState)

rewriter_builder.add_edge(START, "eval_graph")
rewriter_builder.add_edge("eval_graph", "evaluator_analyzer")
rewriter_builder.add_conditional_edges(
    "evaluator_analyzer", evaluator_router, ["rewriter", "__end__"]
)
rewriter_builder.add_edge("rewriter", "rewriter_human_feedback")
rewriter_builder.add_conditional_edges(
    "rewriter_human_feedback", rewriter_human_feedback_router, ["rewriter", "__end__"]
)

graph = rewriter_builder.compile()
