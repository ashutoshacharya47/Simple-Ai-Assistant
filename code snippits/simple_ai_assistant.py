# standard library imports
import os
from types import SimpleNamespace

# Third-party imports
from openai import OpenAI
from dotenv import load_dotenv

# Local Modules
from tools import TOOLS , run_tool
from Utilities.utilities import log


load_dotenv() #by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []

MAXSTEP=5

messages.append(
          {
                "role":"system",
                "content":"act as a humble ai assistant"
          }
    )

def stream_chat(history):
      stream = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=history,
            tools = TOOLS,
            tool_choice="auto",
            stream=True
      )

      full_response = ""
      calls = {}
      label_printed = False

      try:
            for chunk in stream:
                  if not chunk.choices:
                        continue

                  delta = chunk.choices[0].delta

                  if delta.content:
                        if not label_printed:
                              print("Assistant: ", end="", flush=True)
                              label_printed = True
                        print(delta.content, end="", flush=True)
                        full_response += delta.content

                  for tc in (delta.tool_calls or []):
                        obj = calls.setdefault(tc.index, 
                                          SimpleNamespace(id = None, function = SimpleNamespace(name = "", arguments = "")))

                        if tc.id:
                              obj.id = tc.id

                        if tc.function and tc.function.name:
                              obj.function.name += tc.function.name

                        if tc.function and tc.function.arguments:
                              obj.function.arguments += tc.function.arguments
      except KeyboardInterrupt:
            print("\nStream interrupted by user.")
            calls={}

      if label_printed:
            print()

      calls_list = []
      for key in sorted(calls):
            calls_list.append(calls[key])

      return full_response , calls_list

def build_tool_calls_payload(tool_calls):
      payload = []
      for tool_call in tool_calls:
            tool_call_dict = {
                  "type": "function",
                  "id" : tool_call.id,
                  "function" : {
                        "name" : tool_call.function.name,
                        "arguments" : tool_call.function.arguments
                  },
            }
            payload.append(tool_call_dict)
      return payload


while True:
      user_input = input("\nYOU: ")

      if user_input.lower() in ["exit" , "quit", "end", "bye", "see ya", "tata"]:
            break

      messages.append(
            {
                  "role":"user",
                  "content":user_input
            }
      )

      for step in range(MAXSTEP):
            full_response , tool_calls = stream_chat(messages)
            

            if not tool_calls:
                  messages.append({
                        "role" : "assistant",
                        "content" : full_response
                  })
                  break

            log(f"Step {step+1}: model requested {len(tool_calls)} tool calls")

            messages.append({
                  "role" : "assistant",
                  "content" : full_response,
                  "tool_calls" : build_tool_calls_payload(tool_calls)
            })

            for tool_call in tool_calls:
                  result = run_tool(tool_call)
                  messages.append({
                        "role" : "tool",
                        "tool_call_id" : tool_call.id,
                        "content": result,
                  })

      else:
            fallback = "Sorry, I could not finish the task within step limit."
            messages.append({
                  "role" : "assistant",
                  "content" : fallback
            })
            print("Assistant: " + fallback)
            continue

