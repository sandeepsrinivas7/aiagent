from agents import main_agent

if __name__ == "__main__":
    print("Welcome to the Multi-Agent System! (Type 'exit' to quit)")
    print("You can ask for the weather in a city, or news about a topic.")
    print("-" * 50)
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit']:
            break
            
        answer = main_agent(user_input)
        print(f"Agent: {answer}")