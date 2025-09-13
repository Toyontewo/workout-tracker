import requests
import os
import datetime

API_KEY = os.environ.get("API_KEY")   # <--Your API Key
APP_ID = os.environ.get("APP_ID")     # <--Your NutritionIX app ID

query_input = input("Query: ")
endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"

today = datetime.datetime.now()
day = today.strftime("%d")
month = today.strftime("%m")
year = today.strftime("%Y")
date = f"{day}/{month}/{year}"
time = today.strftime("%X")


SHEET_ENDPOINT = os.environ.get("SHEET_ENDPOINT")    # <--SHEET ENDPOINT
SHEET_KEY = os.environ.get("SHEET_KEY")              # <--YOUR SHEET KEY

headers = {
    "Content-Type": "application/json",
    "x-app-id": APP_ID,
    "x-app-key": API_KEY
}

sheety_headers = {
    "Authorization": SHEET_KEY
}

query = {
    "query": query_input
}

response = requests.post(url=endpoint, json=query, headers=headers)
data = response.json()

for exercise in data["exercises"]:
    sheety_body = {
        "workout": {
            "date": date,
            "time": time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"],

        }
    }
    sheety_response = requests.post(SHEET_ENDPOINT, json=sheety_body, headers=sheety_headers)
    if sheety_response.status_code in (200, 201):
        print("Added:", sheety_response.json()["workout"])
    else:
        print("Error:", sheety_response.status_code, sheety_response.text)

# print(response.json())

