# News App

## Description
A Python application that fetches up to 20 of the latest news articles from the last 7 days based on a keyword. It then sends an email update with the articles formatted in HTML. The email features a main title and individual article titles in bold.

## Prerequisites
- Python 3.x
- `requests` library
- `python-dotenv` library

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd News\ App
    ```
    (Replace `<repository_url>` with the actual URL if this were a real repository)

2.  **Install dependencies:**
    ```bash
    pip install requests python-dotenv
    ```

3.  **Create a `.env` file:**
    In the root directory of the project, create a file named `.env` and add the following environment variables:

    ```
    API_KEY="your_news_api_key"
    KEY_WORD="your_search_keyword"
    MAIL_SENDER="your_sender_email@gmail.com"
    SENDER_PASSWORD="your_sender_email_app_password"
    MAIL_RECEIVER="your_receiver_email@example.com"
    LAN="en"
    ```
    - `API_KEY`: Get this from [News API](https://newsapi.org/).
    - `KEY_WORD`: The keyword you want to search for news (e.g., "technology", "sports").
    - `MAIL_SENDER`: Your Gmail address that will send the emails.
    - `SENDER_PASSWORD`: An [App Password](https://support.google.com/accounts/answer/185833?hl=en) for your Gmail account. You will need to enable 2-Factor Authentication on your Google account to generate this.
    - `MAIL_RECEIVER`: The email address where you want to receive the news updates.
    - `LAN`: The language of the news articles (e.g., "en" for English).

## Usage

Run the application directly from your terminal:
```bash
python main.py
```
The script will automatically fetch news from the last 7 days and send the email to the specified receiver without requiring any user input.

## Important Note on SSL Certificate Verification
The `send_email.py` script is configured to bypass SSL certificate verification to avoid a potential `ssl.SSLCertVerificationError`. This is not recommended for production environments as it can be a security risk. For production use, it is advised to properly configure SSL certificates.