import argparse
import web_socket_get_price
import rest_get_price


def main():
    parser = argparse.ArgumentParser(description="Stock CLI")
    parser.add_argument("-s", "--symbol", type=str, help="The stock symbol to query")
    parser.add_argument("-c", "--client", type=str, help="The client to use")
    args = parser.parse_args()

    if args.symbol:
        print(f"Querying stock symbol: {args.symbol}")
    else:
        print("Hello from stock! Use --help for options.")

    if args.client:
        print(f"Using client: {args.client}")
        if args.client == "websocket" or args.client == "w":
            web_socket_get_price.main(args.symbol)
        elif args.client == "rest" or args.client == "r":
            rest_get_price.main(args.symbol)
    else:
        print("No client specified. Using default client.")


if __name__ == "__main__":
    main()
