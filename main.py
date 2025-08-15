import streamlit as st
from agents import *
from gemini_client import * 
from workflow import travel_planning_workflow

st.set_page_config(page_title="Travel Planner", page_icon=":airplane:", layout="wide")
st.title("Multi-Agent Travel Planner")

st.sidebar.header("Gemini API Key setup ")
gemini_api_key = st.sidebar.text_input("Enter your Gemini API Key", type="password")

if not gemini_api_key:
    st.warning("Please enter your Gemini API key to start")
    st.stop()
    
# User inputs
st.header("Travel Preferences")
user_request = st.text_input("Describe your travel prefrences", value = "Adventure holiday")
season = st.selectbox("Select Season", ["Summer", "Winter", "Spring", "Autumn"])
activity = st.selectbox(
    "Select main Activity",
    ["Adventure", "Beach","chilling", "Cultural", "Nature", "Natural", "Romantic", "historical"]
)
origin = st.text_input("Enter your origin city", value="Kathmandu")

if st.button("Plan My Trip"):
    with st.spinner("Planning your trip..."):
        try:
            plan = travel_planning_workflow(
                user_request=user_request,
                season=season.lower(),
                activity=activity.lower(),
                origin=origin,
                gemini_api_key=gemini_api_key
            )
            
            st.success("Trip planned successfully!")
            st.write(plan)
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
