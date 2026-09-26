from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

prompt = """
You are a Java interviewer.

Create 3 Core Java interview questions.

For each question provide:

1. Question
2. Four options
3. Correct answer
4. Short explanation

Topic: Java inheritance
"""

response = llm.invoke(prompt)

print(response.content)