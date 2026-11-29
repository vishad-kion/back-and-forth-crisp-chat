from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

MODEL = "gpt-5-nano"

MODEL_INSTRUCTIONS = (
    "Scan user input and identify Context, Role, Instruction, Specifcation and Post-check (CRISP). "
    "If one of those CRISP parts cannot be identified, do not answer. "
    "Don't show CRISP analysis or reasoning. "
    "Ask user to provide missing CRISP parts. "
    "If user refuses, that is fine, just execute to the best of your ability. "
    "Don't ask to clarify CRISP parts more than once per prompt."
)

print("Hello, what's on your mind today?")

history = []


while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break


    history.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model = MODEL,
        instructions = MODEL_INSTRUCTIONS,
        input = history
        )
    print(response.output_text)
    
    
    history.append({"role": "assistant", "content": response.output_text })