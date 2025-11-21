import os
from dotenv import load_dotenv
import requests
from send_email import send_email
from datetime import date, timedelta

load_dotenv()

# key word

key_word = os.getenv("KEY_WORD")

# time delta
d = int(input("I am interested in news in the last (eg. 1,7,30,365) days: "))
t = date.today() - timedelta(days=d)


# API
api_key = os.getenv("API_KEY")

url = f"https://newsapi.org/v2/everything?q={key_word}&from={t}&sortBy=publishedAt&apiKey={api_key}"

# Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
text_to_send = ""
for article in content["articles"]:
       if article["title"] is not None:
              text_to_send = text_to_send + 2*"\n" + article["title"] + "\n" + article["description"]

# Send an eMail
send_email(text_to_send, subject=key_word.title())

