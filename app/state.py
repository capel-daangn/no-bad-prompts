from langchain_core.messages import AnyMessage
from langgraph.graph import add_messages
from typing import Annotated, Literal, Optional, TypedDict
from pydantic import BaseModel, Field
import operator


class InputState(BaseModel):
    prompt: str
    max_persona: int


class Router(BaseModel):
    logic: str
    type: Literal["more-info", "proceed"]


class Persona(BaseModel):
    name: str = Field(description="Name of the persona.")
    role: str = Field(description="Role of the persona in the context of the topic.")
    description: str = Field(
        description="Description of the persona focus, concerns, and motives."
    )
    generated_user_input: str = Field(
        description="Generated user input for the persona."
    )

    @property
    def persona(self) -> str:
        return f"Name: {self.name}\nRole: {self.role}\nDescription: {self.description}\nGenerated User Input: {self.generated_user_input}\n"


class PersonaGroup(BaseModel):
    persona_group: list[Persona] = Field(
        description="Comprehensive list of persona with their roles and generated user input.",
    )


class GeneratedUserResponse(BaseModel):
    generated_user_response: str = Field(
        description="Generated user responses for the persona."
    )


class ExecutorState(BaseModel):
    system_prompt: str = Field(description="Prompt for the executor.")
    persona: Persona = Field(description="Persona for the executor.")


class AgentState(InputState, PersonaGroup):
    messages: Annotated[list[AnyMessage], add_messages]
    router: Router = Field(default_factory=lambda: Router(type="proceed", logic=""))
    generated_user_responses: Annotated[list[str], operator.add] = Field(
        description="Generated user responses for the persona.", default_factory=list
    )
