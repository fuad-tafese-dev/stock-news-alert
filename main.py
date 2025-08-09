import requests
from newsapi import NewsApiClient
from twilio.rest import Client

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME.
## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number.

#Optional: Format the SMS message like this

"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
ALPHA_VANTAGE_API_KEY = "key"
NEWS_API_KEY = "key"
TWILIO_ACCOUNT_SID = "key"
TWILIO_AUTH_TOKEN = "key"
TWILIO_SENDER_PHONE_NUMBER = "key"


url = "https://www.alphavantage.co/query"
params = {
    "function": "GLOBAL_QUOTE",
    "symbol": STOCK,
    "apikey": ALPHA_VANTAGE_API_KEY
}
response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()
stock_change = data["Global Quote"]["09. change"]
stock_change_percent = float(data["Global Quote"]["10. change percent"][:-1])
print(data)
print(stock_change)
print(stock_change_percent)
if stock_change_percent > 5:
    tesla_msg_header = f"TSLA: 🔺{stock_change_percent}%"
else:
    tesla_msg_header = f"TSLA: 🔻{stock_change_percent}%"
message_body = f"{tesla_msg_header}\n"
if (stock_change_percent > 5) or (stock_change_percent < -5):
    newsapi = NewsApiClient(api_key=NEWS_API_KEY)

    # Get top news about the company
    articles = newsapi.get_everything(q=COMPANY_NAME, language='en', sort_by='relevancy')
    top_3 = articles['articles'][:3]
    for article in (top_3):
        message_body+=f"Title:{article["title"]}\nDescription:{article["description"]}\nURL:{article["url"]}\n\n"
        print("Title:", article["title"])
        print("Description:", article["description"])
        print("URL:", article["url"])
    print(message_body)

    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        body="Hello Fuad, this is a test message from Python!",
        from_=TWILIO_SENDER_PHONE_NUMBER,
        to="+251967820769 " # Your phone number
    )

    print("Message sent! SID:", message.sid)








