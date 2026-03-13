import argparse
import matplotlib.pyplot as plt
from tabulate import tabulate
import requests
import csv
import os
from datetime import datetime


API = "5K18VGI67JL17VF3"
api_key = {
    "api_key" : API
}
def current_price(ticker):
    x = requests.get(f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={ticker}&apikey={API}")
    file_name = "file_name.csv"
    current_data = x.json()

    """port = {}
    port["function"] = current_data["function"]
    port["symbol"] = current_data["symbol"]
    port["api_key"] = current_data["api_key"]"""
    latest_date = list(current_data["Time Series (Daily)"].keys())[0]
    return float(current_data["Time Series (Daily)"][latest_date]["4. close"])
def save_current(ticker):
    file_name = "current_prices.csv"
    current = current_price(ticker)
    timestamp = datetime.now()
    file_exists = os.path.exists(file_name)
    with open(file_name, mode='a', newline='') as csv1:
        writer = csv.DictWriter(csv1, fieldnames=["ticker", "price", "timestamp"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({"ticker": ticker, "price": current, "timestamp": timestamp})


def open_current(ticker):
    file_name = "current_prices.csv"
    if not os.path.exists(file_name):
        print(f"No saved price data found. Run --save {ticker} first.")
        return []
    with open(file_name, newline='') as file:
        reader = csv.DictReader(file)
        return [row for row in reader if row["ticker"] == ticker]



def historical_price(ticker):
    y = requests.get(f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={ticker}&interval=5min&apikey={API}')
    historical_data = y.json()
    file_his = "file_his.csv"
    time_series = historical_data["Time Series (5min)"]
    history = []
    for timestamp, values in time_series.items():
        history.append({
            "timestamp": timestamp,
            "open": float(values["1. open"]),
            "high": float(values["2. high"]),
            "low": float(values["3. low"]),
            "close": float(values["4. close"]),
            "volume": int(values["5. volume"])
        })
    return history
def save_historical(ticker):
   file_his = "file_his.csv"
   historical = historical_price(ticker)
   fieldnames = ["timestamp"]
   with open(file_his,mode='a') as file:
        his_write = csv.DictWriter(file,fieldnames=fieldnames)
        his_write.writeheader()
        his_write.writerows(historical)

   """his = {}
       his["function"] = historical_data["function"]
       his["symbol"] = historical_data["symbol"]
       his["interval"] = historical_data["interval"]
       his["api_key"] = historical_data["api_key"]"""
   


def load_portofolio(): # gi pretvara vo lista od dicts
    os.makedirs("data", exist_ok=True)# proveruva dali postoi fileot, ako postoi runnuva
    if not os.path.exists("portofolio.csv"):
        return []
    with open('portofolio.csv', newline='') as file:
        list1 = []
        port_reader = csv.DictReader(file)
        for row in port_reader:
            list1.append(row)
    return list1
def save_portofolio(holdings): # dodava vo nov csv file

    with open('portofolio.csv', 'w', newline='') as csv1file:
        fieldnames = ["ticker","shares","buy_price","date_bought"]
        writer = csv.DictWriter(csv1file,fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(holdings)
    return holdings
def add_portofolio(ticker,shares,buy_price):
    portofolio = load_portofolio()
    upd_dict = {
        "ticker":ticker,
        "shares":shares,
        "buy_price":buy_price,
        "date_bought":datetime.now().strftime("%A, %d %B %Y, %I:%M %p") #readable string go pretvara
        }
    portofolio.append(upd_dict)
    save_portofolio(portofolio)

def get_current_prices(holdings):
    prices = {}
    for holding in holdings:
        ticker = holding["ticker"]
        prices[ticker] = current_price(ticker)
    return prices

def calc_procent(holding,current_price): #shares, procent, dollar,

    shares = float(holding["shares"])
    buy_price = float(holding["buy_price"])
    dollar_gain = float((current_price-buy_price)*shares)
    percent = float(((current_price-buy_price)/buy_price)*100)
    return dollar_gain,percent

def portofolio_summary(holdings):
    prices = get_current_prices(holdings)
    summary = []
    total_value = 0
    for holding in holdings:
        ticker = holding["ticker"]
        calcp = prices[ticker]
        dollar_gain, percent_gain = calc_procent(holding, calcp)
        total_value_stock = float(holding["shares"]) * calcp
        total_value += total_value_stock

        summary.append({
            "ticker": ticker,
            "shares": holding["shares"],
            "buy_price": holding["buy_price"],
            "current_price": calcp,
            "dollar_gain": round(dollar_gain, 2),
            "percent_gain": round(percent_gain, 2),
            "total_value": round(total_value_stock, 2)
        })

    return summary, round(total_value, 2)

def show_current(ticker):
    data = open_current(ticker)
    if not data:
        return
    timestamps = [row["timestamp"] for row in data]
    prices = [float(row["price"]) for row in data]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(timestamps, prices, color="#7fff6e", linewidth=2)
    ax.set(xlabel="Time", ylabel="Price", title=f"{ticker.upper()} Price History")
    ax.grid(alpha=0.2)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    fig.savefig(f"{ticker}_chart.png")
    plt.show()

parser = argparse.ArgumentParser(description="Stock Portfolio Tracker")
parser.add_argument("--add", nargs=3, metavar=("TICKER", "SHARES", "BUY_PRICE"))
parser.add_argument("--remove", metavar="TICKER")
parser.add_argument("--show", action="store_true")
parser.add_argument("--plot",metavar="TICKER")
parser.add_argument("--save", metavar="TICKER")
args = parser.parse_args()

if args.add:
    ticker, shares, buy_price = args.add
    add_portofolio(ticker, float(shares), float(buy_price))
    print(f"Added {shares} shares of {ticker.upper()} at ${buy_price}")
elif args.save:
    save_current(args.save)
    print(f"Saved price for {args.save.upper()}")
elif args.plot:
    show_current(args.plot)
elif args.remove:
    loader = load_portofolio()
    loader = [h for h in loader if h["ticker"] != args.remove.upper()]
    save_portofolio(loader)
    print(f"Removed {args.remove.upper()} from portfolio")
elif args.show:
    holdings = load_portofolio()
    if not holdings:
        print("Your portfolio is empty.")
    else:
        summary, total = portofolio_summary(holdings)
        print(tabulate(summary, headers="keys"))
        print(f"\nTotal portfolio value: ${total}")







