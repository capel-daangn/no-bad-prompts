from typing import Literal
from pydantic import BaseModel, Field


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


class EvalGraphRouter(BaseModel):
    eval_graph_router_logic: str = Field(description="Logic for the router.")
    type: Literal["improvable", "sufficient"] = Field(description="Type of the router.")


class ImprovedPrompt(BaseModel):
    improved_prompt: str = Field(description="Improved prompt.")
    improved_prompt_logic: str = Field(description="Logic for the improved prompt.")
