# Stock News Alert

A Python script that watches Tesla's stock price (TSLA) using Alpha Vantage daily data, detects when the closing price moves by 5% or more compared with the previous day, fetches related Tesla news headlines from NewsAPI, formats an alert message with the price move and top articles, and sends an SMS via Twilio.

## Features
- Fetches daily TSLA prices from the Alpha Vantage `TIME_SERIES_DAILY` API
- Compares the latest two closing prices and calculates the percentage change
- When the move is 5% or more, queries NewsAPI for recent Tesla articles sorted by popularity
- Builds an alert message with the direction (🔺/🔻), percentage change, and the top 3 headlines with brief descriptions, and prints it
- Sends an SMS through Twilio (the script currently sends a test message body; switch the `body` argument to the formatted `message_body` to deliver the full alert by SMS)

## Tech stack
- Python (`requests`, `twilio`)
- Alpha Vantage API (stock prices)
- NewsAPI (news headlines)
- Twilio (SMS)

## How it works
1. `main.py` requests daily TSLA data from Alpha Vantage and extracts the two most recent closing prices.
2. It computes the percentage difference between them.
3. If the absolute change is at least 5%, it fetches Tesla news from NewsAPI and formats the top 3 articles into an alert message.
4. It prints the message and sends an SMS using the Twilio client.

## Setup and run
There is no `requirements.txt` in this repository; install the packages the code imports:

```bash
git clone https://github.com/fuad-tafese-dev/stock-news-alert.git
cd stock-news-alert
pip install requests twilio
```

Set the configuration values at the top of `main.py` (names only — use your own credentials and never commit real secrets): `STOCK_API_KEY`, `NEWS_API_KEY`, `TWILIO_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_PHONE_NUMBER`, and `MY_PHONE_NUMBER`.

Run it:

```bash
python main.py
```

## Author
Fuad Tafese — github.com/fuad-tafese-dev
