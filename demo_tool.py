import anthropic
import sys


client = anthropic.Anthropic()


def run(user_input: str) -> str:
    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=512,
        system="You are a helpful assistant.",
        messages=[{"role": "user", "content": user_input}]
    )
    return message.content[0].text
    


if __name__ == '__main__':
    print(run(sys.argv[1])) 
