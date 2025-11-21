import os
from dotenv import load_dotenv
import requests
from send_email import send_email
from datetime import date, timedelta

load_dotenv()

# key word
key_word = os.getenv("KEY_WORD")

# time delta
#d = int(input("I am interested in news in the last (eg. 1,7,30,365) days: "))
d = 7
t = date.today() - timedelta(days=d)


# API
api_key = os.getenv("API_KEY")

# Language
lan = os.getenv("LAN")

url = (f"https://newsapi.org/v2/everything?"
       f"q={key_word}"
       f"&from={t}"
       f"&sortBy=publishedAt"
       f"&apiKey={api_key}"
       f"&language={lan}"
       )

# Make a request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles, description and URL
text_to_send = f"<H4>&#x1F449; LATEST NEWS: {key_word.title()} &#x1F448;</H4>"
for article in content["articles"][0:20]:
       if article["title"] is not None:
              text_to_send += "<br><br>" + \
                            f"<b>{article['title']}</b>" + "<br>" + \
                            article["description"] + "<br>" + \
                            article["url"] + "<br>"

# Send an eMail
send_email(text_to_send, subject=key_word.title())

