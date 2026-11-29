# Back and Forth CRISP
A console chat built on the OpenAI Responses API that coaches you to write better prompts using the CRISP framework: Context, Role, Instructions, Specifications and Post-Checks.
# What it does
You type a message. The bot checks it for the five CRISP parts. If any are missing, it asks you for them before answering. If you would rather skip that, say "proceed" and it answers to the best of its ability. It remembers the whole conversation, so short replies like "proceed" still make sense.
# Setup
1.  Clone this repository.
2.  Install the packages with pip install -r requirements.txt.
3.  Create a file called .env in the project folder and add your key: OPENAI_API_KEY=your-key-here
The .env file is listed in .gitignore, so your key is never uploaded.
# How to run
Run crisp_chat.py from your editor or with python crisp_chat.py. Type your message at the You: prompt. Type quit to exit.
# How it works
• The CRISP rules live in a single instructions string, so the bot behaves the same way on every turn.
• Every message is stored in a history list as a role and its content, and the whole list is sent each turn. That is how the bot remembers.
• The bot asks about missing CRISP parts only once per prompt.
Built with
Python, the OpenAI Python SDK and python-dotenv.
