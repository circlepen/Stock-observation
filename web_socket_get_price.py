import os
from dotenv import load_dotenv
from fugle_marketdata import WebSocketClient

load_dotenv()


def handle_message(message):
    print(f"message: {message}")


def handle_connect():
    print("connected")


def handle_disconnect(code, message):
    print(f"disconnect: {code}, {message}")


def handle_error(error):
    print(f"error: {error}")


def main(symbol):
    api_key = os.getenv("API_KEY")
    client = WebSocketClient(api_key=api_key)
    stock = client.stock
    stock.on("connect", handle_connect)
    stock.on("message", handle_message)
    stock.on("disconnect", handle_disconnect)
    stock.on("error", handle_error)
    stock.connect()
    stock.subscribe({"channel": "trades", "symbol": symbol})
