import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load your Azure settings from the .env file
load_dotenv()

# Initialize the Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),  
    api_version=os.getenv("OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

print(f"Connecting to Azure Endpoint: {os.getenv('AZURE_OPENAI_ENDPOINT')}")
print("Fetching your available deployments...\n")

try:
    # In Azure, client.models.list() returns your Deployments
    deployments = client.models.list()
    
    print("Here are the Deployment Names you can use in your code:")
    print("-" * 50)
    
    # Loop through and print the ID (Deployment Name)
    count = 0
    for deployment in deployments:
        print(f"✅ {deployment.id}")
        count += 1
        
    if count == 0:
        print("No deployments found. Your IT admin might need to assign them to this API key.")
    else:
        print("-" * 50)
        print(f"Total deployments found: {count}")
        print("\nNote: To use one of these, change the AZURE_DEPLOYMENT_NAME in your .env file.")

except Exception as e:
    print(f"\nAn error occurred while fetching models: {e}")