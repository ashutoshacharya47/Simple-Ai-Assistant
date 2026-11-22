import os

Start_sequence = "\033[90m"
End_sequence = "\033[0m"

def log(text):
    if os.getenv("Debug") == "True":
        print(f"    {Start_sequence}{text}{End_sequence}")