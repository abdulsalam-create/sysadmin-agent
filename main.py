import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from mock_network import MockNetworkManager

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
network = MockNetworkManager()

def get_tools():
    return [
        {
            "type": "function",
            "function": {
                "name": "check_server_status",
                "description": "Get the current status and CPU usage of a network server.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "server_id": {
                            "type": "string",
                            "description": "The ID of the server to check (e.g., 'web-01', 'db-01')"
                        }
                    },
                    "required": ["server_id"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "restart_server",
                "description": "Restart a server that is offline or experiencing high CPU usage.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "server_id": {
                            "type": "string",
                            "description": "The ID of the server to restart"
                        }
                    },
                    "required": ["server_id"]
                }
            }
        }
    ]

def execute_function(function_name, arguments):
    args = json.loads(arguments)
    server_id = args.get("server_id")
    
    if function_name == "check_server_status":
        return network.check_server_status(server_id)
    elif function_name == "restart_server":
        return network.restart_server(server_id)
        
    return f"Error: Unknown function {function_name}"

def run_conversation(user_prompt):
    print(f"\nUser: {user_prompt}")
    
    messages = [
        {
            "role": "system", 
            "content": "You are a network operations assistant. Use the provided tools to manage the network. Respond concisely."
        },
        {
            "role": "user", 
            "content": user_prompt
        }
    ]
    
    while True:
        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=messages,
            tools=get_tools(),
            tool_choice="auto"
        )
        
        response_message = response.choices[0].message
        
        # If the model wants to call tools, execute them and loop again
        if response_message.tool_calls:
            messages.append(response_message)
            
            for tool_call in response_message.tool_calls:
                print(f"System: Agent executing '{tool_call.function.name}' with args: {tool_call.function.arguments}")
                
                function_response = execute_function(
                    tool_call.function.name, 
                    tool_call.function.arguments
                )
                
                print(f"System: Tool response: {function_response}")
                
                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": tool_call.function.name,
                    "content": function_response
                })
        else:
            # If there are no tool calls, it's the final text response!
            print(f"\nAssistant: {response_message.content}")
            break

if __name__ == "__main__":
    if not os.getenv("GEMINI_API_KEY"):
        print("Error: Please set GEMINI_API_KEY in the .env file")
        exit(1)
        
    run_conversation("Can you check the status of web-02? If it's offline, go ahead and restart it.")
