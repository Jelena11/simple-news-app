import os
from dotenv import load_dotenv
import requests

load_dotenv()


# API
api_key = os.getenv("API_KEY")
url = "https://newsapi.org/v2/everything?q=healthcare&" \
       "from=2025-10-19&sortBy=publishedAt&api" \
       "Key=" + api_key

#Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

#Access the article titles and description
for article in content["articles"]:
       print(content["title"])
       print(content["description"])
