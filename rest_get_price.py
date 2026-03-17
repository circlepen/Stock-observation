from fugle_marketdata import RestClient

client = RestClient(api_key="YOUR_API_KEY")
stock = client.stock  # Stock REST API client


def main(symbol):
    print(stock.intraday.quote(symbol=symbol))
