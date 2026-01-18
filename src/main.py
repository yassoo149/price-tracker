import requests

def main():
    url = "https://example.com"
    response = requests.get(url, timeout=10)
    print("Status code:", response.status_code)
    print(response.text[:200])

if __name__ == "__main__":
    main()
