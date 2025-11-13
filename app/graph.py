from app.state import AgentState, ExecutorState, InputState, HumanFeedbackState
from langgraph.graph import StateGraph, START, END
from app.node import (
    planner,
    evaluator,
    executor,
    create_persona_group,
    persona_router,
    rewriter,
    evaluator_analyzer,
    loop_human_feedback,
    loop_router,
)

planner_builder = StateGraph(
    state_schema=AgentState, input=InputState, output=AgentState
)
planner_builder.add_node(planner)
planner_builder.add_node(create_persona_group)
planner_builder.add_edge(START, "planner")
planner_builder.add_edge("planner", "create_persona_group")
planner_builder.add_edge("create_persona_group", END)


actor_builder = StateGraph(
    state_schema=AgentState, input=ExecutorState, output=AgentState
)
actor_builder.add_node(executor)
actor_builder.add_edge(START, "executor")
actor_builder.add_edge("executor", END)


reflector_builder = StateGraph(
    state_schema=AgentState, input=AgentState, output=AgentState
)
reflector_builder.add_node(evaluator)
reflector_builder.add_node(evaluator_analyzer)
reflector_builder.add_node(rewriter)
reflector_builder.add_edge(START, "evaluator")
reflector_builder.add_edge("evaluator", "evaluator_analyzer")
reflector_builder.add_edge("evaluator_analyzer", "rewriter")
reflector_builder.add_edge("rewriter", END)


# loop_builder = StateGraph(state_schema=AgentState, input=AgentState, output=AgentState)
# loop_builder.add_node(loop_human_feedback)

# loop_builder.add_edge(START, "loop_human_feedback")
# loop_builder.add_conditional_edges("loop_human_feedback", loop_router, ["actor", END])


builder = StateGraph(state_schema=AgentState, input=InputState, output=AgentState)
builder.add_node("planner", planner_builder.compile())
builder.add_node("actor", actor_builder.compile())
builder.add_node("reflector", reflector_builder.compile())
# builder.add_node("loop", loop_builder.compile())
builder.add_node(loop_human_feedback, input=HumanFeedbackState)

builder.add_edge(START, "planner")
builder.add_conditional_edges("planner", persona_router, ["actor"])
builder.add_edge("actor", "reflector")
builder.add_edge("reflector", "loop_human_feedback")
builder.add_conditional_edges("loop_human_feedback", loop_router, ["actor", END])
# builder.add_edge("loop", END)

graph = builder.compile(interrupt_before=["loop_human_feedback"])
