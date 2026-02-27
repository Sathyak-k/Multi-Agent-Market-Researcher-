# Multi-Agent-Market-Researcher
AI-powered Multi-Agent Market Researcher built using CrewAI and Streamlit that performs company analysis and real-time product price comparison across multiple platforms to identify the best value option using autonomous financial, market, and price analysis agents.
Overview

The Multi-Agent Market Researcher is an AI-powered market analysis system built using a collaborative multi-agent architecture integrated with the Mistral Large Language Model (LLM).

This system simulates a real-world market research team where multiple AI agents work together to:

Collect market data

Analyze trends and competitors

Generate business insights

Create structured research reports

The project is built using Python, Streamlit, and LiteLLM, with Mistral API integration for intelligent content generation.

🧠 How It Works

The system divides the research task into specialized agents:

🔍 Research Agent

Gathers relevant market information based on user query.

📈 Analysis Agent

Analyzes trends, competitors, risks, and opportunities.

💡 Insight Agent

Generates strategic business insights.

📝 Report Agent

Compiles a final structured market research report.

Each agent communicates sequentially to produce a comprehensive final output.

🏗️ Project Structure
Multi-Agent-Market-Researcher/
│
├── app.py               # Streamlit main application
├── agents.py            # Multi-agent logic
├── requirements.txt     # Required Python packages
├── .env                 # API key configuration
└── README.md            # Project documentation
🛠️ Technologies Used

Python

Streamlit

LiteLLM

Mistral AI API

Multi-Agent Architecture

Prompt Engineering

🔑 Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/your-username/Multi-Agent-Market-Researcher.git
cd Multi-Agent-Market-Researcher
2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Add Mistral API Key

Create a .env file in the root directory:

MISTRAL_API_KEY=your_api_key_here
▶️ Run the Application
streamlit run app.py

Open in browser:

http://localhost:8501
