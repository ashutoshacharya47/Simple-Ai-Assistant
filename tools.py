from datetime import datetime
import requests

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text

def get_user_city():
    return "Kanpur";

TOOLS = [
    {
        "type" : "function",
        "function" : {
            "name" : "get_current_time",
            "description" : "Returns the current date and time as a formatted string",
            "paramters" : {
                "type" : "object",
                "properties" : {}
            },
        },
    },
    {
        "type" : "function",
        "function": {
            "name": "get_city_weather",
            "description" : "Returns the current weather for a given city",
            "paramters" : {
                "type" : "object",
                "properties" : {
                    "city" : {
                        "type" : "string",
                        "description" : "City to get weather for.",
                    }
                },
                "required" : ["city"]
            },
        },
    },
    {
        "type" : "function",
        "function" : {
            "name" : "get_user_city",
            "description" : "Returns the city of user where they live, use it when user ask his city , home, location",
            "parameter" : {
                "type" : "object",
                "properties" : {}
            },
        },
    },
]

FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time" : get_current_time,
    "get_city_weather" : get_city_weather,
    "get_user_city"    : get_user_city,
}