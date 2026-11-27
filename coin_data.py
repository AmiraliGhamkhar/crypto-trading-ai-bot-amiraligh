import requests
import json 


from config import CMC_API_KEY
from coinmarketcap import CoinMarketCap


# cmc = CoinMarketCap(api_key=CMC_API_KEY)
class CoinData:
    def __init__(self,coin):
        self.coin = coin 
        
    def fetch_coin_data(self):
        URL = "https://pro-api.coinmarketcap.com/v2/simple/price"

        HEADERS = {
            "X-CMC_PRO_API_KEY":CMC_API_KEY,
            "Accept":"application/json"
        }

        PARAMS = {
            "symbol":self.coin,
            "convert":"USD",
            "include_all":"true",
            "skip_invalid":"true"
        }

        response = requests.get(
            URL,
            headers=HEADERS,
            params=PARAMS,
            timeout=20
        )

        response.raise_for_status()
        payload = response.json()
        
        return payload