import requests
query = input("What are you intrested in today ? ")
api = "b166d14853064a84ab661360de6ddfac"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-05-05&sortBy=publishedAt&apiKey={api}"

r = requests.get(url)
data = r.json()

articles = data["articles"]

for article in articles:
    print(article["title"])
    print(article["url"])
    print("****************************************************************************************")