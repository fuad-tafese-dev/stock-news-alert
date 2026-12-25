# Stock News Alert

I made this small script when I was learning how to use APIs in Python. It checks Tesla's stock price (TSLA) and if the price changed a lot since yesterday, it looks for news about Tesla so I can understand why.

How it works is pretty simple. First it gets the daily prices from Alpha Vantage. Then it takes the closing price of the last two days and calculates the percentage change. If the change is 5% or more, up or down, it asks NewsAPI for recent Tesla articles and takes the top 3 headlines. After that it builds a message with the percentage and the headlines and prints it. It also sends an SMS with Twilio.

To be honest, the SMS part is still a bit rough. Right now the code sends a test message, not the full alert. The alert text is already prepared in a variable called `message_body`, I just need to change the `body` argument in the Twilio call to use it. I kept it like this while testing so I don't waste my Twilio balance.

## Running it

There is no requirements file, you just need:

```
pip install requests twilio
```

Then put your own keys at the top of `main.py`. The names are `STOCK_API_KEY` (Alpha Vantage), `NEWS_API_KEY` (NewsAPI), `TWILIO_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_PHONE_NUMBER` and `MY_PHONE_NUMBER`. Don't commit your real keys.

```
python main.py
```

If the price did not move much that day, nothing much happens, and that is expected. One day I want to make it check more than one company, but for now it is only Tesla.

Fuad Tafese — github.com/fuad-tafese-dev
