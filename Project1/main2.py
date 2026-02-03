import requests
import json

city = input("Enter city name hre: ")

url = f"http://api.weatherapi.com/v1/current.json?key=3ad053f7f12f475ebf5134143260202&q={city}&aqi=yes"

r=requests.get(url)
# print( type (r.text))
wdic = json.loads(r.text)
w=wdic["current"]["temp_c"]

print(w)
