from agents import parse_query
from apis import fetch_weather, fetch_news

def test_parse_weather_query():
    result = parse_query("What is the weather like in Tokyo?")
    assert result["intent"] == "weather"
    assert "Tokyo" in result["entity"]

def test_parse_news_query():
    result = parse_query("Show me the latest news about Artificial Intelligence")
    assert result["intent"] == "news"
    assert result["entity"].lower() in ["artificial intelligence", "ai"]

def test_unknown_query():
    result = parse_query("How do I bake a cake?")
    assert result["intent"] == "unknown"