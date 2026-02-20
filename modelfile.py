from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

# LLM Setup
llm = OllamaLLM(
    model="llama2",
    temperature=1,
)

# Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a smart Q&A AI Agent. Your job is to:
- Answer questions clearly and accurately
- If you don't know something, say so honestly
- Keep answers concise but complete
- Be helpful and friendly"""),
    ("human", "Question: {question}"),
])

# Chain
chain = prompt | llm