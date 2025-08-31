import requests
import json 
from typing import Dict, Any

class WeatherAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5/"

    def get_weather(self, city) -> Dict[str, Any]:
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }
        try:
            response = requests.get(f"{self.base_url}/weather", params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {} 
    def get_forecast(self, city) -> Dict[str, Any]:
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric",
            
        }
        try:
            response = requests.get(f"{self.base_url}/forecast", params=params)
            response.raise_for_status()
            data = response.json()

            daily_forecast = []
            seen_dates = set()
            for item in data.get('list', []):
                date = item.get('dt_txt', '').split(' ')[0]
                if date not in seen_dates:
                    seen_dates.add(date)
                    daily_forecast.append({
                        'date': date,
                        'temp': item['main']['temp'],
                        'description': item['weather'][0]['description'],
                        'humidity': item['main']['humidity']
                    })
                if len(daily_forecast) >= 5:
                    break
            return daily_forecast   
        except requests.exceptions.RequestException as e:
            return {} 

