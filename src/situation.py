import requests
import json


URL = (
    "http://ssgdisplayjson.sports2i.com/Api/RECORD/KBO_BATTOTAL_SITUATION"
)

params = {
    "G_DS": "20220402"
}

try:
    response = requests.get(
        URL,
        params=params,
        timeout=30
    )
    
    print("request sent:", response.url)
    print("response status code:", response.status_code)
    print("content type:", response.headers.get("Content-Type"))
    
    response.raise_for_status()  # Raise an exception for HTTP errors
    
    data = response.json()  # Parse the JSON response
    
    print(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=4
        )[:100]
    )
    
except requests.exceptions.RequestException as e:
    print("An error occurred:", e)
except ValueError as e:
    print("An error occurred while parsing JSON:", e)
    print(response.text[:2000])