from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS , FUNCTION_NAME_TO_FUNCTION_MAP
import json
import os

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
                "content":"act as a humble ai assistant and answer in less than 50 words"
          }
    )


while True:
      user_input = input("\nYOU: ")

      if user_input.lower() in ["exit" , "quit", "end", "bye", "see ya"]:
            break

      messages.append(
            {
                  "role":"user",
                  "content":user_input
            }
      )

      for step in range(MAXSTEP):
            response = client.chat.completions.create(
                        model=os.getenv("MODEL"),
                        messages=messages,
                        tools = TOOLS
                  )
            
            msg = response.choices[0].message

            if not msg.tool_calls:
                  break

            messages.append(msg)

            for tool_call in msg.tool_calls:
                  func_name = tool_call.function.name
                  func_args = json.loads(tool_call.function.arguments or  {})

                  try:
                        fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
                        result = fn(**func_args)
                  except Exception as e:
                        result = f"Error while running {func_name} : {e}"

                  messages.append({
                        "role" : "tool",
                        "tool_call.id" : tool_call.id,
                        "content": str(result),
                  })

      else:
            fallback = "Sorry, I could not finish the task within step limit."
            messages.append({
                  "role" : "assistant",
                  "content" : fallback
            })
            print("Assistant: " + fallback)
            continue


      messages.append({
            "role" : "assistant",
            "content" : msg.content
      })

      print("Assistant: " + (msg.content or ""))

