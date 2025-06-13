from langchain_core.messages import AnyMessage
from langgraph.graph import add_messages
from typing import Annotated, Optional
from pydantic import BaseModel, Field
import operator
from app.schema import EvalGraphRouter, PersonaGroup, Persona, ImprovedPrompt


class InputState(BaseModel):
    prompt: str = Field(description="Prompt to be evaluated")
    max_persona: int = Field(description="Maximum number of persona to be generated.")


class ExecutorState(BaseModel):
    system_prompt: str = Field(description="System Prompt for the executor.")
    persona: Persona = Field(description="Persona for the executor.")


class HumanFeedbackState(BaseModel):
    human_feedback: Optional[str] = Field(
        description="Human feedback for the prompt.", default=""
    )


class AgentState(InputState, PersonaGroup, HumanFeedbackState, ImprovedPrompt):
    messages: Annotated[list[AnyMessage], add_messages]
    generated_user_responses: Annotated[list[str], operator.add] = Field(
        description="Generated user responses for the persona.", default_factory=list
    )
    result: str = Field(description="Result of the prompt.")
    eval_graph_router: EvalGraphRouter = Field(
        description="Router for the eval graph.",
    )
