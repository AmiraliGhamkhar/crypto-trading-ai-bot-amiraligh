from coin_data import CoinData

BTC = CoinData("BTC")
data_btc = BTC.fetch_coin_data()
print(data_btc)


