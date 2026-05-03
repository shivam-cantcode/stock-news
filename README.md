# Stock News Alert System

This Python script monitors stock price changes and sends news updates via SMS when significant changes occur.

##  Features

- Fetches daily stock data using Alpha Vantage API
- Calculates percentage change between last two closing prices
- If change > 1%, fetches latest news articles
- Sends top 3 headlines via SMS using Twilio

---

##  Technologies Used

- Python
- Requests
- Twilio API
- Alpha Vantage API
- News API

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/stock-news-alert.git
cd stock-news-alert
