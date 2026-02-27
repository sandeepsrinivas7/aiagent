import os
import json
from openai import AzureOpenAI # Changed this import
from dotenv import load_dotenv
from apis import fetch_weather, fetch_news
from database import check_cache, save_to_cache

load_dotenv()

# Initialize the Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),  
    api_version=os.getenv("OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def parse_query(user_query):
    """Uses OpenAI to determine if it's a weather or news query and extracts the keyword."""
    system_prompt = """
    You are an intelligent router. Analyze the user's query and output a JSON object with two keys:
    1. 'intent': either 'weather' or 'news' or 'unknown'
    2. 'entity': the city name for weather, or the topic for news.
    Example: {"intent": "weather", "entity": "London"}
    Example: {"intent": "news", "entity": "Technology"}
    Only return raw JSON.
    """
    
    response = client.chat.completions.create(
        model=os.getenv("AZURE_DEPLOYMENT_NAME"), # Uses 'gpt-41-gs' from .env
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ],
        temperature=0
    )
    
    try:
        content = response.choices[0].message.content.strip()
        if content.startswith("```json"):
            content = content[7:-3]
        return json.loads(content)
    except json.JSONDecodeError:
        return {"intent": "unknown", "entity": ""}

def main_agent(user_query):
    # 1. Check Vector Database first
    cached_response = check_cache(user_query)
    if cached_response:
        return f"[Retrieved from Vector DB Cache]\n{cached_response}"

    # 2. Parse the query using OpenAI
    parsed_data = parse_query(user_query)
    intent = parsed_data.get("intent")
    entity = parsed_data.get("entity")

    # 3. Route to the correct sub-agent (API)
    response = ""
    if intent == "weather":
        print(f"(Routing to Weather Agent for location: {entity})...")
        response = fetch_weather(entity)
    elif intent == "news":
        print(f"(Routing to News Agent for topic: {entity})...")
        response = fetch_news(entity)
    else:
        return "I can only help with weather and news queries."

    # 4. Save to Vector Database
    save_to_cache(user_query, response)
    
    return f"[Fetched from API]\n{response}"