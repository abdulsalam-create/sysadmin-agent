# Sysadmin Function Calling Agent

This is a portfolio project showing how LLM function calling works. It simulates a network operations AI assistant. You can tell it to check server statuses and restart them, and it will figure out which tools to use on its own.

## What it does

Instead of just chatting, the AI is hooked up to a fake local network (managed in mock_network.py). It uses the OpenAI Python SDK and the Gemini API to:
1. Parse what you want it to do.
2. Decide if it needs to check a server or restart one.
3. Return the exact JSON needed to trigger the Python functions.
4. Read the results and tell you what it did.

## How to run it

You need a free Gemini API key from Google AI Studio to run this.

1. Make a virtual environment so you do not mess up your system packages:
   python -m venv venv

2. Activate the environment:
   venv\Scripts\activate

3. Install the required packages:
   pip install -r requirements.txt

4. Rename .env.example to .env and put your Gemini API key in it.

5. Run the main script:
   python main.py

Take a look at the console output when you run it. You will see the exact back and forth conversation between the AI and the local Python script.
