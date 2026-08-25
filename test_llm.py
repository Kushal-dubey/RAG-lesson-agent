from app.utils.llm import llm


response = llm.invoke(
    "Reply with exactly: LLM connection successful."
)

print(response.content)
