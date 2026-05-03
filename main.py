import requests
from  twilio.rest import Client

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"





stock_params= {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey":STOCK_API_KEY,
}

response = requests.get(STOCK_ENDPOINT,params=stock_params)
data = response.json()["Time Series (Daily)"]
data_lists = [value for (key,value) in data.items()]
yesterday_data = data_lists[0]
yesterday_closing_price = yesterday_data["4. close"]
print(yesterday_closing_price)

day_before_yesterday = data_lists[1]
day_before_closing_price = day_before_yesterday["4. close"]
print(day_before_closing_price)

difference = abs(float(yesterday_closing_price) - float(day_before_closing_price))
print(difference)

diff_percent = difference/float(yesterday_closing_price)*100
print(diff_percent)



if diff_percent > 1:
    NEW_PARAMETERS = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME,
    }

    news_response = requests.get(NEWS_ENDPOINT,params=NEW_PARAMETERS)
    articles = news_response.json()["articles"]

    three_articles = articles[:3]





    formatted_article = [f"Headlines: {article['title']}.\n Brief: {article['description']}" for article in three_articles]

    client=Client(TWILIO_ACCOUNT_SID,TWILIO_AUTH_TOKEN)
    for article in formatted_article:
        message = client.messages.create(
            body=article,
            from_="",
            to=""

        )




