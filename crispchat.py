from openai import OpenAI
from dotenv import load_dotenv #gets key from .env file

#load_dotenv() #loads key from .env into the environment


# creates an object called client, which is an instance of the OpenAI class that has the SDK tools
client = OpenAI() # purpose is to communicate the request with the OpenAI Response API and retrieve response back. it also reads the API key from the environment

MODEL = "gpt-5-nano" #selecting the model this way, easier to change model if you have it assigned to a variable


# this is just to model the way I want the AI model to behave. the difference between this and the prompt is that the 
# model will prioritize these instructions over what the prompt says.

# by my design, I thought it useful to make it such that the model identifies CRISP parts of the prompt
# if it can't, it prompts the user to fill in the missing CRISP parts of the request; they can deny and move on
# problem: need chat history - so we add that
MODEL_INSTRUCTIONS = (
    "Scan user input and identify Context, Role, Instruction, Specification and Post-check (CRISP). "
    "If one of those CRISP parts cannot be identified, do not answer. "
    "Don't show CRISP analysis or reasoning. "
    "Ask user to provide missing CRISP parts. "
    "If user refuses, that is fine, just execute to the best of your ability. "
    "Don't ask to clarify CRISP parts more than once per prompt."
)

print("Hello, what's on your mind today?") #initial greeting outside the loop

history = [] #  created an empty list to hold message dictionaries for chat history


while True: #start loop to get the multi-turn conversation
    user_input = input("You: ") #adds a users place to type next to

    #this is a way to exit the loop - exiting the loop ends the conversation
    if user_input.lower() == "quit":
        break

    # after each prompt, who gave the prompt AND what the prompt was is appended to the list
    history.append({"role": "user", "content": user_input}) 


    response = client.responses.create( # ask API to generate the answer and store in variable response.
        model = MODEL,
        instructions = MODEL_INSTRUCTIONS,
        input = history # now the model constantly gets the history + the new prompt
        )
    print(response.output_text) # outputs response in text in the console.
    
    # adds who gave the response (the AI model) AND it's response.
    history.append({"role": "assistant", "content": response.output_text }) 


    #testing patch pilot github pull request review