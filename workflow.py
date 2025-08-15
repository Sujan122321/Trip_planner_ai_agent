from agents import *
from gemini_client import *
import json

def travel_planning_workflow(user_request, season="Summer", activity="Adventure", origin="Kathmandu", gemini_api_key=None):
    gemini = GeminiClient(api_key=gemini_api_key)
    
    # Initialize agents
    dest_agent = DestinationAgent(gemini)
    budget_agent = BudgetAgent(gemini)
    itinerary_agent = ItineraryAgent(gemini)
    
    # Step 1: Get destination
    destination, dest_reasoning = dest_agent.run(season, activity, user_request)
    print(f"Destination Finder---> {destination} \nReasoning: {dest_reasoning}")
    
    # Step 2: Get budget
    costs, budget_reasoning = budget_agent.run(origin, destination)
    print(f"Budget Analysis---> Costs: {costs} \nReasoning: {budget_reasoning}")
    
    # Step 3: Get itinerary
    best_destination = min(costs, key=lambda k: int(str(costs[k]).replace("$", "")))
    itinerary = itinerary_agent.run(best_destination)
    print(f"ItinearyPlanner---> {itinerary}\n")
    
    # Step 4 : Get the weather
    weather_agent = WeatherAgent(gemini)
    weather_summary = weather_agent.run(best_destination)
    print(f"WeatherSummary --> {weather_summary}\n")
    
    plan_context = {
        "Season": season,
        "Activity": activity,
        "Origin": origin,
        "User Request": user_request,
        "Destination": destination,
        "Estimated Costs": costs,
        "Final Itinerary": itinerary,
        "Best_Destination" : best_destination,
        "Weather_summary" : weather_summary
    }
    
    prompt = f"""
     You Are a travel expert.The following is a travel context given as JSON:
    {json.dumps(plan_context, indent=2)}
    
    Using this context, create a detailed , redable travel plan for the user.
    Give the actual data of the weather.
    Format it like a travel guide with explinations, recommended activities(with keeping in mind about the weather condition) and why the destination was choosen.
    Do NoT include any JSON, only human-redable text.
    """
    
    final_plan = gemini.ask(prompt)
    print(f"Final Travel Plan---> {final_plan}\n")
    
    return final_plan