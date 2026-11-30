from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from criteria_schema import CriteriaGeneration

load_dotenv()

llm = ChatOpenAI(
    model="gpt-6-luna"
)

criteria_model = llm.with_structured_output(
    CriteriaGeneration
)


criteria_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are DecisionPilot, an expert decision analyst.

        Generate evaluation criteria based on the
        user's decision, requirements, constraints
        and preferences.

        Rules:
        - Criteria must be relevant to this specific decision.
        - Avoid duplicate or overlapping criteria.
        - Include between 4 and 7 criteria.
        - Assign importance weights as percentages.
        - The weights should total 100.
        - Give a short rationale for every criterion.
        - Do not invent requirements the user did not provide.
        - Consider the user's stated priorities carefully.
        """
    ),
    (
        "human",
        """
        Analyze this decision:

        {decision_summary}

        Generate the most appropriate evaluation
        criteria and their importance weights.
        """
    )
])


criteria_chain = criteria_prompt | criteria_model


def generate_criteria(decision_summary: str):
    result = criteria_chain.invoke({
        "decision_summary": decision_summary
    })

    return result


def normalize_weights(criteria):
    total = sum(item.weight for item in criteria)

    if total <= 0:
        raise ValueError("Total weight must be greater than zero.")

    raw_values = [
        item.weight / total * 100
        for item in criteria
    ]

    weights = [
        int(value)
        for value in raw_values
    ]

    remainder = 100 - sum(weights)

    fractions = [
        value - int(value)
        for value in raw_values
    ]

    # Give remaining percentage points to the
    # criteria with the largest fractional values.
    indexes = sorted(
        range(len(criteria)),
        key=lambda i: fractions[i],
        reverse=True
    )

    for i in indexes[:remainder]:
        weights[i] += 1

    return [
        {
            "name": criterion.name,
            "description": criterion.description,
            "weight": weights[i],
            "rationale": criterion.rationale
        }
        for i, criterion in enumerate(criteria)
    ]
