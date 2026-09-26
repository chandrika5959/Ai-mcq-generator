from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate


llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert educational assessment generator.

        Generate multiple-choice questions based only
        on the supplied study material.
        """
    ),

    (
        "human",
        """
        Subject: {subject}

        Difficulty: {difficulty}

        Number of questions: {number}

        Study Material:
        {text}
        """
    )
])


chain = prompt | llm


response = chain.invoke({

    "subject": "Java",

    "difficulty": "Medium",

    "number": 3,

    "text": """
    Java inheritance allows a class to acquire
    properties and methods from another class.

    The extends keyword is used for class inheritance.
    """
})


print(response.content)