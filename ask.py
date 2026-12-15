from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

print("Ask Claude anything. Type 'quit' to stop.")

while True:
    question = input("\nYour question: ")

    if question.strip().lower() == "quit":
        break
    if not question.strip():
        continue

    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=500,
        messages=[{"role": "user", "content": question}],
    )

    answer = "".join(block.text for block in response.content if block.type == "text")
    print("\nClaude:", answer)
    print("Tokens:", response.usage.input_tokens, "in,", response.usage.output_tokens, "out")