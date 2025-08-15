# Trip_planner_ai_agent
  
## Project Overview

Trip_planner_ai_agent is an intelligent travel planning application that leverages multi-agent architecture and Gemini AI to help users plan trips based on their preferences, budget, and weather conditions. The app provides destination suggestions, budget analysis, itineraries, and weather summaries for personalized travel planning.

## Main Features

- Multi-agent system for travel planning
- Destination recommendation based on user preferences
- Budget analysis and cost estimation
- Automated itinerary generation
- Real-time weather summary for destinations
- Streamlit web interface for easy interaction

## Usage

1. Ensure you have set up the virtual environment and installed dependencies (see Setup section above).
2. Obtain a Gemini API key from Google.
3. Run the application:

```powershell
streamlit run main.py
```

4. Enter your Gemini API key in the sidebar and fill in your travel preferences to get a personalized travel plan.

## Entry Point

- The main entry point is `main.py`, which launches the Streamlit web app.

## Author

- Sujan Shrestha

## License

This project is licensed under the MIT License. See the LICENSE file for details.
  
## Setup: Creating a Virtual Environment

To set up and run this project, it is recommended to use a Python virtual environment. Follow these steps:

### 1. Create a Virtual Environment

Open PowerShell and run:

```powershell
python -m venv venv
```

### 2. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

Your environment is now ready to run the Trip Planner AI Agent.



### Utilizations
-  Google gemini as a LLM
- Weather api for the live weather data
- dummy cost is made for the cost estimation