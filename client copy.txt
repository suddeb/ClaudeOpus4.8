import anthropic


client = anthropic.Anthropic()


def call_with_retry(prompt: str) -> str:
    # TODO: add retry on RateLimitError
    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=256,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text
