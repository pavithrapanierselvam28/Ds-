from openai import OpenAI

client = OpenAI(
    api_key=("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"),
    base_url="https://api.groq.com/openai/v1"
)

print("Groq client connected successfully!")