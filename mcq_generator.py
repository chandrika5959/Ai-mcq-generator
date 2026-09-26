from typing import Literal

from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
class MCQ(BaseModel):

    question: str = Field(
        description="The multiple choice question"
    )

    option_a: str = Field(
        description="Option A"
    )

    option_b: str = Field(
        description="Option B"
    )

    option_c: str = Field(
        description="Option C"
    )

    option_d: str = Field(
        description="Option D"
    )

    answer: Literal["A", "B", "C", "D"] = Field(
        description="The correct answer"
    )

    explanation: str = Field(
        description="Explanation of the correct answer"
    )
class MCQResponse(BaseModel):

    questions: list[MCQ]
def create_llm():

    return ChatOllama(
        model="llama3.2",
        temperature=0
    )
MCQ_PROMPT = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert educational assessment generator.

        Your job is to generate multiple-choice questions
        from the supplied study material.

        Follow these rules:

        1. Generate exactly the requested number of questions.
        2. Each question must have exactly four options.
        3. Options must be A, B, C and D.
        4. Only one option must be correct.
        5. The answer must be A, B, C or D.
        6. Provide a short explanation.
        7. Do not generate duplicate questions.
        8. Use only information from the supplied study material.
        9. Do not invent facts.
        10. Match the requested difficulty.
        """
    ),

    (
        "human",
        """
        Subject:
        {subject}

        Difficulty:
        {difficulty}

        Number of questions:
        {number}

        Study Material:
        {text}
        """
    )

])
def generate_mcqs(
    text,
    number,
    subject,
    difficulty
):

    llm = create_llm()

    structured_llm = llm.with_structured_output(
        MCQResponse
    )

    chain = MCQ_PROMPT | structured_llm

    result = chain.invoke({

        "text": text,

        "number": number,

        "subject": subject,

        "difficulty": difficulty

    })

    return result

