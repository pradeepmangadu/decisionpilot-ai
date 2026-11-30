from pydantic import BaseModel, Field


class DecisionCriterion(BaseModel):
    name: str = Field(
        description="Short name of the evaluation criterion"
    )

    description: str = Field(
        description="What this criterion means for the decision"
    )

    weight: int = Field(
        description="Importance weight as a percentage"
    )

    rationale: str = Field(
        description="Why this criterion matters for the user's decision"
    )


class CriteriaGeneration(BaseModel):
    criteria: list[DecisionCriterion] = Field(
        description="The recommended evaluation criteria"
    )

    explanation: str = Field(
        description="Brief explanation of how the criteria were selected"
    )