import requests

def call_api(url: str) -> dict:
    response = requests.get(url)
    
    if response.status_code != 200:
        print(f"Lỗi {response.status_code}: {url}")
        return {}
    
    return response.json()