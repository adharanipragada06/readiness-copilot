from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=200,
    messages=[
        {"role": "user", "content": "In one sentence, what is a release readiness check?"}
    ],
)

print(response.content[0].text)
print(response.usage)