# Sysadmin Function Calling Agent

A small portfolio project that shows how LLM function calling works in practice. The assistant simulates a network operations AI: you tell it in plain English to check a server or restart one, and it decides which tool to use on its own.

## What it does

The AI is connected to a fake local network managed in `mock_network.py`. It uses the OpenAI Python SDK pointed at the Groq API (free tier) with the Qwen model to:

1. Parse what you want it to do
2. Decide whether it needs `check_server_status` or `restart_server`
3. Return the exact JSON arguments needed to call the Python functions
4. Read the tool results and tell you what happened

## How to run it

You need a free Groq API key from https://console.groq.com

1. Create a virtual environment:
   ```
   python -m venv venv
   ```

2. Activate it:
   ```
   venv\Scripts\activate        (Windows)
   source venv/bin/activate     (Linux/macOS)
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Rename `.env.example` to `.env` and put your Groq API key in it.

5. Run the main script:
   ```
   python main.py
   ```

## Example output

```
$ python main.py

User: Can you check the status of web-02? If it's offline, go ahead and restart it.
System: Agent executing 'check_server_status' with args: {"server_id": "web-02"}
System: Tool response: Server web-02 is offline with 0% CPU usage.
System: Agent executing 'restart_server' with args: {"server_id": "web-02"}
System: Tool response: Success: Server web-02 has been restarted.

Assistant: web-02 was offline, so I checked its status and restarted it. It is now back online with low CPU usage.
```

You can see the full back and forth between the model and the Python tool layer in the console. That loop is the point of the project: the model picks the tools, the code runs them, and the results go back into the conversation.
