from typing import cast, Literal
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_core.runnables import RunnableConfig
from app.llm import load_model
from app.state import (
    AgentState,
    Router,
    PersonaGroup,
    ExecutorState,
    GeneratedUserResponse,
)
from app.prompt import (
    ANALYZER_PROMPT,
    PLANNER_PROMPT,
    MORE_INFO_PROMPT,
    EVALUATION_PROMPT,
    # GENERATED_USER_INPUT_INSTRUCTION,
    PERSONA_PROMPT,
)
from langgraph.constants import Send

model = load_model()


def analyzer(state: AgentState, *, config: RunnableConfig) -> dict[str, Router]:
    messages = [
        SystemMessage(content=ANALYZER_PROMPT),
        HumanMessage(content=state.prompt),
    ]
    response = model.with_structured_output(Router).invoke(messages)
    return {"router": response}


def router(state: AgentState) -> Literal["ask_for_more_info", "planner"]:
    type = state.router.type
    if type == "more-info":
        return "planner"
        # return "ask_for_more_info"
    if type == "proceed":
        return "planner"


def ask_for_more_info(
    state: AgentState, *, config: RunnableConfig
) -> dict[str, list[BaseMessage]]:
    messages = [
        SystemMessage(content=MORE_INFO_PROMPT.format(logic=state.router.logic))
    ] + state.messages
    response = model.invoke(messages)
    return {"messages": [response]}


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
    return {"messages": [response]}
