# main.py

from fastapi import FastAPI
import yfinance as yf

app = FastAPI()

@app.get("/")
def home():
    return {"message": "DevOps Project"}

@app.get("/stock/{ticker}")
def stock(ticker: str):
    data = yf.Ticker(ticker)
    info = data.info

    return {
        "symbol": ticker,
        "price": info.get("currentPrice")
    }