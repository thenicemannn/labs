import requests

def show_requests():
    try:
        response = requests.get("https://example.com", timeout=5)
        print(response.status_code)
    except requests.RequestException:
        print("Помилка підключення")
# Надсилає HTTP-запит до сайту.
