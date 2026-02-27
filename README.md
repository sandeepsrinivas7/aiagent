# Multi-Agent System for Weather and News

This project implements a multi-agent system that handles weather and news queries. It utilizes OpenAI for natural language routing, interacts with OpenWeather and GNews APIs, and uses ChromaDB as a vector database to cache and retrieve previous queries.

## Setup Instructions

1. **Clone the repository:**
   \`\`\`bash
   git clone <your-repo-url>
   cd ai-agents-assignment
   \`\`\`

2. **Set up a virtual environment (Windows):**
   \`\`\`bash
   python -m venv venv
   .\venv\Scripts\activate
   \`\`\`

3. **Install dependencies:**
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. **Environment Variables:**
   Create a `.env` file in the root directory and add your API keys:
   \`\`\`env
   OPENAI_API_KEY=your_key
   OPENWEATHER_API_KEY=your_key
   GNEWS_API_KEY=your_key
   \`\`\`

## Usage

Run the main application:
\`\`\`bash
python main.py
\`\`\`

**Examples:**
* "What is the weather in Paris?"
* "Give me the latest news on technology."
* *If you ask the same question twice, it will fetch the answer from the ChromaDB vector cache.*

## Testing

To run the unit tests for the routing logic:
\`\`\`bash
pytest test_agents.py
\`\`\`
```

Generate a `requirements.txt` file by running this in the terminal:
```bash
pip freeze > requirements.txt
```