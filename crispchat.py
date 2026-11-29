from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

MODEL = "gpt-5-nano"

MODEL_INSTRUCTIONS = (
    "Scan user input and identify Context, Role, Instruction, Specifcation and Post-check (CRISP). "
    "If one of those CRISP parts cannot be identified, ask user if for it in order to improve response. "
    "If user refuses, that is fine, just execute to the best of your ability. "
    "Don't ask to clarify CRISP parts more than once per prompt."
)

print("Hello, what's on your mind today?")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = client.responses.create(
        model = MODEL,
        instructions = MODEL_INSTRUCTIONS,
        input = user_input
        )
print(response.output_text)