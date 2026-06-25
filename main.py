from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="llama3.2")
template = """
You are an expert in answering questions about Video games
Here is detailed review about video games: {reviews}
Here is the question to answer: {question}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    question = input("Enter your question (q to quit): ") 
    if question.lower() == "q":
        break

    docs = retriever.invoke(question)

    # Convert docs to string
    reviews = "\n\n".join([doc.page_content for doc in docs])

    result = chain.invoke({
        "reviews": reviews,
        "question": question
    })

    print(result)