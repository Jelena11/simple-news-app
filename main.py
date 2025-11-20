import os
from dotenv import load_dotenv
import requests
from send_email import send_email

load_dotenv()


# API
api_key = os.getenv("API_KEY")
url = "https://newsapi.org/v2/everything?q=healthcare&" \
       "from=2025-10-19&sortBy=publishedAt&api" \
       "Key=" + api_key

# Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
text_to_send = ""
for article in content["articles"]:
       if "title" is not None:
              text_to_send = text_to_send + 2*"\n" + article["title"] + "\n" + article["description"]


# Send an eMail
send_email(text_to_send)

