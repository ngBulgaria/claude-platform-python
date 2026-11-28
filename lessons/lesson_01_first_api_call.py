from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

response = client.messages.create(
    model = "claude-haiku-5-5",
    max_tokens = 200,
    messages = [
        {"role": "user", "content": "Explain what API is in one sentence"}
    ]
)

print(response.content[0].text)
print(response.usage)