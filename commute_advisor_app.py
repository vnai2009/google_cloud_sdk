"""
Smart Commute Advisor - Interactive Web Application
Uses Streamlit + Google Gemini ADK for intelligent commute recommendations
"""

import streamlit as st
import os
import requests
import asyncio
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.adk.runners import InMemoryRunner
from google.adk.sessions import InMemorySessionService
from google.genai import types


# Configure page
st.set_page_config(
    page_title="🚗 Smart Commute Advisor",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main { padding: 0rem 1rem; }
    .stTabs [data-baseweb="tab-list"] { gap: 2rem; }
    h1 { color: #1976d2; text-align: center; }
    .weather-card { 
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .recommendation-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("# 🚗 Smart Commute Advisor")
st.markdown("### Get intelligent commute recommendations based on real-time weather and traffic")

# Sidebar
with st.sidebar:
    st.title("⚙️ Configuration")
    
    # API Key
    api_key = st.text_input(
        "Google API Key",
        value=os.environ.get('GOOGLE_API_KEY', ''),
        type="password",
        help="Get one from https://aistudio.google.com"
    )
    
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
        st.success("✅ API Key configured")
    else:
        st.warning("⚠️ Please provide API Key")
    
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "False"
    
    st.divider()
    st.info("This app uses real-time weather data and Gemini AI to provide commute recommendations.")


# Weather Function
@st.cache_data(show_spinner=False)
def get_weather_forecast(location: str) -> dict:
    """
    Returns the weather for the given location using Open-Meteo API (free, no key required)
    """
    try:
        # Geocode location
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={location}&count=1&language=en&format=json"
        geo_response = requests.get(geo_url, timeout=5)
        geo_data = geo_response.json()
        
        if not geo_data.get('results'):
            return {"error": f"Weather data for {location} not found."}
        
        result = geo_data['results'][0]
        lat, lon = result['latitude'], result['longitude']
        
        # Get weather data
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code,relative_humidity_2m,wind_speed_10m&temperature_unit=celsius"
        weather_response = requests.get(weather_url, timeout=5)
        weather_data = weather_response.json()
        
        current = weather_data.get('current', {})
        temp = current.get('temperature_2m', 'N/A')
        humidity = current.get('relative_humidity_2m', 'N/A')
        wind_speed = current.get('wind_speed_10m', 'N/A')
        weather_code = current.get('weather_code', 0)
        
        weather_description = {
            0: "Clear Sky", 1: "Mainly Clear", 2: "Partly Cloudy", 3: "Overcast",
            45: "Foggy", 48: "Foggy", 51: "Light Drizzle", 61: "Slight Rain",
            63: "Moderate Rain", 65: "Heavy Rain", 71: "Slight Snow",
            73: "Moderate Snow", 75: "Heavy Snow", 95: "Thunderstorm"
        }.get(weather_code, "Unknown")
        
        return {
            "location": location,
            "temperature": temp,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "condition": weather_description,
            "description": f"The weather in {location} is currently {weather_description} with a temperature of {temp}°C, {humidity}% humidity, and wind speed {wind_speed} km/h.",
            "lat": lat,
            "lon": lon
        }
    
    except Exception as e:
        return {"error": f"Error fetching weather: {str(e)}"}


def generate_google_maps_url(origin: str, destination: str) -> str:
    """Generate Google Maps embed URL"""
    origin_encoded = origin.replace(" ", "+")
    destination_encoded = destination.replace(" ", "+")
    api_key = os.environ.get('GOOGLE_API_KEY', '')
    
    return f"https://www.google.com/maps/embed/v1/directions?key={api_key}&origin={origin_encoded}&destination={destination_encoded}&mode=driving"


def create_weather_tool():
    """Create FunctionTool for weather"""
    return FunctionTool(get_weather_forecast_simple)


def get_weather_forecast_simple(location: str) -> str:
    """Simple weather function for agent"""
    result = get_weather_forecast(location)
    if "error" in result:
        return result["error"]
    return result["description"]


# Main Content - Tabs
tab1, tab2, tab3 = st.tabs(["🎯 Get Recommendation", "📊 Weather Comparison", "ℹ️ About"])

with tab1:
    st.subheader("Enter Your Commute Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        origin = st.text_input(
            "📍 Where are you now?",
            value="Point Cook",
            placeholder="Enter your current location",
            key="origin"
        )
    
    with col2:
        destination = st.text_input(
            "📍 Where do you want to go?",
            value="Melbourne CBD",
            placeholder="Enter your destination",
            key="destination"
        )
    
    # Get commute button
    if st.button("🚀 Get Commute Recommendation", key="get_recommendation", use_container_width=True):
        if not origin or not destination:
            st.error("❌ Please enter both origin and destination")
        else:
            with st.spinner("🔄 Analyzing your commute..."):
                try:
                    # Get weather
                    origin_weather = get_weather_forecast(origin)
                    dest_weather = get_weather_forecast(destination)
                    
                    if "error" in origin_weather:
                        st.error(f"❌ {origin_weather['error']}")
                    elif "error" in dest_weather:
                        st.error(f"❌ {dest_weather['error']}")
                    else:
                        # Display weather
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown(f"""
                            <div class="weather-card">
                                <h3>🌤️ {origin}</h3>
                                <p><strong>Temperature:</strong> {origin_weather['temperature']}°C</p>
                                <p><strong>Condition:</strong> {origin_weather['condition']}</p>
                                <p><strong>Humidity:</strong> {origin_weather['humidity']}%</p>
                                <p><strong>Wind:</strong> {origin_weather['wind_speed']} km/h</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with col2:
                            st.markdown(f"""
                            <div class="weather-card">
                                <h3>🌤️ {destination}</h3>
                                <p><strong>Temperature:</strong> {dest_weather['temperature']}°C</p>
                                <p><strong>Condition:</strong> {dest_weather['condition']}</p>
                                <p><strong>Humidity:</strong> {dest_weather['humidity']}%</p>
                                <p><strong>Wind:</strong> {dest_weather['wind_speed']} km/h</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Google Maps
                        st.subheader("📍 Route Map")
                        maps_url = generate_google_maps_url(origin, destination)
                        st.components.v1.iframe(maps_url, height=400)
                        
                        # Run Agent
                        st.subheader("🤖 AI-Powered Recommendation")
                        
                        with st.spinner("🤔 Gemini Agent is analyzing..."):
                            try:
                                # Create weather tool
                                weather_tool = FunctionTool(get_weather_forecast_simple)
                                
                                # Create agent
                                commute_agent = Agent(
                                    model='gemini-2.5-flash',
                                    name='Commute_Agent',
                                    tools=[weather_tool],
                                    instruction="""
                                    You are a professional commute advisor. Help users decide between:
                                    1. Driving (Car) - Best for clear weather, flexible timing
                                    2. Public Transport (Train) - Best for congestion, bad weather
                                    3. Working from Home (WFH) - Best for severe weather, important meetings
                                    
                                    Use the get_weather_forecast_simple tool to check weather for both locations.
                                    Provide specific reasoning based on weather conditions.
                                    """
                                )
                                
                                # Create session and runner
                                session_service = InMemorySessionService()
                                asyncio.run(session_service.create_session(
                                    app_name="commute_web_app",
                                    user_id="web_user",
                                    session_id=f"session_{origin}_{destination}"
                                ))
                                
                                runner = InMemoryRunner(
                                    agent=commute_agent,
                                    app_name="commute_web_app"
                                )
                                runner.session_service = session_service
                                
                                # Prepare prompt
                                prompt = f"I'm commuting from {origin} to {destination} today. Weather at origin: {origin_weather['description']}. Weather at destination: {dest_weather['description']}. Should I drive, take the train, or work from home? Provide detailed reasoning."
                                
                                # Run async
                                async def run_agent():
                                    recommendation = ""
                                    async for event in runner.run_async(
                                        new_message=types.Content(
                                            role="user",
                                            parts=[types.Part.from_text(text=prompt)]
                                        ),
                                        user_id="web_user",
                                        session_id=f"session_{origin}_{destination}"
                                    ):
                                        if event.is_final_response():
                                            recommendation = event.content.parts[0].text
                                    return recommendation
                                
                                recommendation = asyncio.run(run_agent())
                                
                                st.markdown(f"""
                                <div class="recommendation-card">
                                    {recommendation}
                                </div>
                                """, unsafe_allow_html=True)
                                
                                st.success("✅ Recommendation generated successfully!")
                                
                            except Exception as e:
                                st.error(f"❌ Agent Error: {str(e)}")
                                st.info("Make sure your Google API Key is set correctly in the sidebar.")
                
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

with tab2:
    st.subheader("Weather Comparison Between Locations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        compare_location1 = st.text_input("First Location", value="Sydney")
    
    with col2:
        compare_location2 = st.text_input("Second Location", value="Melbourne CBD")
    
    if st.button("Compare Weather", use_container_width=True):
        with st.spinner("Fetching weather data..."):
            loc1_weather = get_weather_forecast(compare_location1)
            loc2_weather = get_weather_forecast(compare_location2)
            
            if "error" not in loc1_weather and "error" not in loc2_weather:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown(f"""
                    <div class="weather-card">
                        <h3>{compare_location1}</h3>
                        <p>{loc1_weather['description']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown(f"""
                    <div class="weather-card">
                        <h3>{compare_location2}</h3>
                        <p>{loc2_weather['description']}</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.error("Could not fetch weather data")

with tab3:
    st.markdown("""
    ## About Smart Commute Advisor
    
    This application helps you make informed decisions about your commute by combining:
    
    ### 🌤️ Real-Time Weather Data
    - Uses Open-Meteo API (free, no key needed)
    - Current temperature, humidity, wind speed
    - Weather condition analysis
    
    ### 📍 Google Maps Integration
    - Displays route between origin and destination
    - Visual route planning
    
    ### 🤖 Gemini AI Analysis
    - Intelligent recommendation engine
    - Considers weather conditions
    - Suggests optimal commute method:
      - **🚗 Driving** - Clear weather, flexible timing
      - **🚂 Train** - Avoid traffic, inclement weather
      - **🏠 Work from Home** - Severe weather, important meetings
    
    ### Features
    - ✅ Real-time weather forecasts
    - ✅ Interactive route maps
    - ✅ AI-powered recommendations
    - ✅ Multi-location comparison
    - ✅ Responsive web interface
    
    ### Technologies
    - **Frontend**: Streamlit
    - **AI**: Google Gemini 2.5 Flash
    - **Weather**: Open-Meteo API
    - **Maps**: Google Maps Embed API
    - **Framework**: Google ADK (Agent Development Kit)
    
    ---
    *Made with ❤️ using Google Cloud SDKs*
    """)

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: #666; font-size: 12px;">
    <p>🚗 Smart Commute Advisor | Powered by Google Gemini AI</p>
    <p>Weather data provided by Open-Meteo • Maps by Google</p>
</div>
""", unsafe_allow_html=True)
