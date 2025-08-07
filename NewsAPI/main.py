
import requests 

query = input("What type of news are you interested in today? \n")
apiKey = "5eae649d584c42a68a3f5b49bf607448"
url = f"https://newsapi.org/v2/everything?q={query}&from=2025-07-05&sortBy=publishedAt&apiKey={apiKey}"
print(url)


c = requests.get(url)

data = c.json()

articles = data["articles"]

for index, article in enumerate(articles):
    print(index + 1, article["title"], article["url"])
    print(article["description"])
    print("\n******************************************************\n")