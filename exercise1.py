import requests
import json

url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"
data = {
    "UCID": "na569",
    "first_name": "Nafisa",
    "last_name": "Ahmed",
    "github_username": "nafisa37",
    "discord_username": "nafisa7159",
    "favorite_cartoon": "Avatar the Last Airbender",
    "favorite_language": "Python",
    "movie_or_game_or_book": "Interstellar",
    "section": "101"
}

headers = {
    "Content-Type" : "application/json"
}

try:
    response = requests.post(url, data=json.dumps(data), headers=headers)
    response.raise_for_status()

    print(f"Status: {response.status_code}")
    print(f"Body: {response.json()}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")