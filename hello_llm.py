import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.anthropic.com/v1/",
    api_key=os.environ["ANTH_API_KEY"],
)
resp = client.chat.completions.create(
    model="claude-haiku-5-5",
    messages=[
        {"role": "user", 
        "content": "Say hello in one sentence."}],
    max_tokens=2000
)
print(resp.choices[0].message.content)
usage = resp.usage
print(f"input tokens:  {usage.prompt_tokens}")
print(f"output tokens: {usage.completion_tokens}")
print(f"total tokens:  {usage.total_tokens}")