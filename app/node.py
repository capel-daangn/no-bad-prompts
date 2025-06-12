from typing import Literal
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_core.runnables import RunnableConfig
from app.llm import load_model
from app.state import (
    AgentState,
    ExecutorState,
    HumanFeedbackState,
)
from app.schema import (
    PersonaGroup,
    GeneratedUserResponse,
    EvalGraphRouter,
)
from app.prompt import (
    EVALUATOR_ANALYZER_PROMPT,
    PLANNER_PROMPT,
    EVALUATION_PROMPT,
    PERSONA_PROMPT,
    REWRITER_PROMPT,
)
from langgraph.constants import Send

model = load_model()


def planner(
    state: AgentState, *, config: RunnableConfig
) -> dict[str, list[BaseMessage]]:
    messages = [
        SystemMessage(content=PLANNER_PROMPT),
        HumanMessage(content=state.prompt),
    ]
    response = model.invoke(messages)
    return {"messages": [response]}


def create_persona_group(state: AgentState):
    prompt = state.prompt
    max_persona = state.max_persona
    human_feedback = ""

    response = model.with_structured_output(PersonaGroup).invoke(
        [
            SystemMessage(
                content=PERSONA_PROMPT.format(
                    prompt=prompt,
                    human_feedback=human_feedback,
                    max_persona=max_persona,
                )
            ),
            HumanMessage(content="Generate the set of persona."),
        ]
    )
    return {"persona_group": response.persona_group}


def persona_router(state: AgentState, *, config: RunnableConfig) -> list[Send]:
    return [
        Send(
            "executor_persona",
            {
                "system_prompt": state.prompt,
                "persona": persona,
            },
        )
        for persona in state.persona_group
    ]


def executor(state: ExecutorState, *, config: RunnableConfig) -> dict[str, str]:
    executor_messages = [
        SystemMessage(content=state.system_prompt),
        HumanMessage(content=state.persona.generated_user_input),
    ]
    executor_response = model.with_structured_output(GeneratedUserResponse).invoke(
        executor_messages
    )
    return {
        "generated_user_responses": [executor_response.generated_user_response],
    }


def evaluator(
    state: AgentState, *, config: RunnableConfig
) -> dict[str, list[BaseMessage]]:
    messages = [
        SystemMessage(
            content=EVALUATION_PROMPT.format(
                evaluation_criteria=state.messages[0].content,
                input_prompt_result=state.generated_user_responses,
            )
        )
    ] + state.messages
    response = model.invoke(messages)
    return {"messages": [response], "result": response.content}


def evaluator_analyzer(
    state: AgentState, *, config: RunnableConfig
) -> dict[str, EvalGraphRouter]:
    messages = [
        SystemMessage(content=EVALUATOR_ANALYZER_PROMPT),
        HumanMessage(content=state.result),
    ]
    response = model.with_structured_output(EvalGraphRouter).invoke(messages)
    return {"eval_graph_router": response}


def evaluator_router(state: AgentState) -> Literal["rewriter", "__end__"]:
    type = state.eval_graph_router.type
    if type == "improvable":
        return "rewriter"
    if type == "sufficient":
        return "__end__"


def rewriter(
    state: AgentState, *, config: RunnableConfig
) -> dict[str, list[BaseMessage]]:
    messages = [
        SystemMessage(
            content=REWRITER_PROMPT.format(
                prompt=state.prompt, human_feedback=state.human_feedback
            )
        ),
        HumanMessage(content=state.result),
    ]
    response = model.invoke(messages)
    return {"messages": [response]}


def rewriter_human_feedback(
    state: HumanFeedbackState, *, config: RunnableConfig
) -> dict[str, list[BaseMessage]]:
    pass


def rewriter_human_feedback_router(state: AgentState) -> Literal["rewriter", "__end__"]:
    if state.result == "success":
        return "rewriter"
    else:
        return "__end__"
