import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEATHER_KEY = os.getenv("OPENWEATHER_API_KEY")
GNEWS_KEY = os.getenv("GNEWS_API_KEY")

def fetch_weather(location):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={WEATHER_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        return f"The current weather in {location} is {temp}°C with {desc}."
    return f"Sorry, I couldn't find weather data for {location}."

def fetch_news(topic):
    url = f"https://gnews.io/api/v4/search?q={topic}&apikey={GNEWS_KEY}&lang=en&max=3"
    response = requests.get(url)
    if response.status_code == 200:
        articles = response.json().get('articles', [])
        if not articles:
            return f"No recent news found for {topic}."
        
        news_summary = f"Here are the latest headlines for {topic}:\n"
        for i, article in enumerate(articles, 1):
            news_summary += f"{i}. {article['title']} ({article['source']['name']})\n"
        return news_summary
    return f"Sorry, I couldn't fetch news for {topic}."