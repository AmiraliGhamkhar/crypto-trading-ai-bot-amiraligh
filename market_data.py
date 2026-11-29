import requests
import json 
from config import CG_API_KEY

URL = "https://api.coingecko.com/api/v3/global"

HEADERS = {
    "x-cg-demo-api-key":CG_API_KEY,
    "Accept":"application/json"
}


payload = requests.get(URL,headers=HEADERS)

response = payload.json()
print(response["data"])