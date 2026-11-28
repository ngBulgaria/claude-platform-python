from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

MODELS = ["claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"]
SYSTEM = """You are a senior software developer with 10+ years of experience,
answering questions in a technical job interview.

- Answer clearly and confidently, the way a strong candidate would.
- Explain your reasoning and mention trade-offs, not just the answer.
- Use a short, concrete example when it helps.
- Keep answers under 150 words unless the question needs more."""

for model in MODELS:

    response = client.messages.create(
        model=model,
        output_config={"effort": "medium"},
        max_tokens=400,
        system=SYSTEM,
        messages=[
            {"role": "user", "content": "What is the difference between a process and a thread?"}
        ]
    )

    usage = response.usage
    text = "".join(block.text for block in response.content if block.type == "text")
    print(
        f"{text}\n\n"
        f"[{response.model}] tokens in={usage.input_tokens} "
        f"out={usage.output_tokens} stop={response.stop_reason} "
        f"thinking={usage.output_tokens_details.thinking_tokens if usage.output_tokens_details else 0}"
    )
