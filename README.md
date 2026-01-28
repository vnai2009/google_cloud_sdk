# 🚗 Smart Commute Advisor - Web Application

A smart commute recommendation system that combines real-time weather data, Google Maps integration, and Gemini AI to help you make the best commute decisions.

## Features

✅ **Real-Time Weather Integration** - Get current weather for any location
✅ **Google Maps Visualization** - See your route on an interactive map  
✅ **AI-Powered Recommendations** - Gemini AI analyzes conditions and recommends commute method
✅ **Multi-Location Support** - Compare weather between different locations
✅ **Responsive Web UI** - Built with Streamlit for seamless user experience

## Installation

### Prerequisites
- Python 3.9+
- Google API Key (get one at https://aistudio.google.com)

### Setup

1. **Clone or navigate to the project directory**
   ```bash
   cd c:\Users\malho\google_cloud_sdk
   ```

2. **Install required packages**
   ```bash
   pip install streamlit google-genai google-adk requests
   ```

3. **Set your Google API Key** (Optional - you can also add it in the web app)
   ```bash
   # Windows PowerShell
   $env:GOOGLE_API_KEY = "YOUR_API_KEY_HERE"
   
   # Windows Command Prompt
   set GOOGLE_API_KEY=YOUR_API_KEY_HERE
   ```

## Running the Application

### Method 1: Using Streamlit (Recommended)

```bash
streamlit run commute_advisor_app.py
```

This will:
- Start a local web server (usually at http://localhost:8501)
- Automatically open the app in your default browser
- Provide a responsive interface for all features

### Method 2: From Jupyter Notebook

Add a new cell with:
```python
import subprocess
subprocess.run(["streamlit", "run", "commute_advisor_app.py"])
```

## Usage

### 1. **Configure API Key**
   - Open the sidebar (click ☰ in top-left)
   - Enter your Google API Key
   - You'll see "✅ API Key configured"

### 2. **Get Commute Recommendation**
   - Go to "Get Recommendation" tab
   - Enter your current location
   - Enter your destination
   - Click "🚀 Get Commute Recommendation"

### 3. **View Results**
   - **Weather Cards** - Real-time weather for origin and destination
   - **Route Map** - Visual map showing your route
   - **AI Recommendation** - Gemini's analysis and suggestion

### 4. **Compare Locations**
   - Go to "Weather Comparison" tab
   - Enter two locations
   - Click "Compare Weather" to see side-by-side comparison

## How It Works

```
User Input (Location A, Location B)
        ↓
    ├─→ Get Weather Data (Open-Meteo API)
    ├─→ Generate Maps Route (Google Maps)
    └─→ Create Gemini Agent Prompt
        ↓
    Run Gemini 2.5 Flash Model
        ↓
    Display Results:
    • Weather Info
    • Route Map
    • AI Recommendation
```

## API Keys Required

### Google API Key
- Get from: https://aistudio.google.com
- Used for: Gemini AI and Google Maps
- Free tier includes generous limits

### Weather API
- Open-Meteo (FREE, no key needed)
- Provides: Temperature, humidity, wind, conditions

## Troubleshooting

### "API Key not configured"
- Make sure you've set the `GOOGLE_API_KEY` environment variable
- Add it in the sidebar of the web app

### "Location not found"
- Use more specific location names (e.g., "Melbourne CBD" instead of "Mel")
- Try alternate names for the location

### Maps not displaying
- Ensure your Google API Key has Maps Embed API enabled
- Check API quotas in Google Cloud Console

### Slow response
- First run might be slower due to weather API calls
- Subsequent requests are cached for performance

## Project Structure

```
google_cloud_sdk/
├── commute_advisor_app.py      # Main Streamlit application
├── Map_v0.1.ipynb               # Jupyter notebook version
└── README.md                     # This file
```

## Technologies Used

- **Frontend**: Streamlit 1.28+
- **AI/ML**: Google Gemini 2.5 Flash
- **Agent Framework**: Google ADK
- **Weather API**: Open-Meteo (free)
- **Maps**: Google Maps Embed API
- **Language**: Python 3.9+

## Features Explained

### 🤖 Smart Commute Recommendations

The AI considers:
- **🚗 Driving** - Recommended for clear weather
- **🚂 Train** - Better for rainy conditions, traffic
- **🏠 WFH** - Suggested for severe weather (heavy rain, snow, storms)

### 📊 Real-Time Weather

Displays:
- Temperature (°C)
- Humidity (%)
- Wind Speed (km/h)
- Weather Condition (Clear, Rainy, Snowy, etc.)

### 📍 Interactive Maps

- Embedded Google Maps showing route
- Visual distance and direction
- Multiple transportation options visible

## Performance Tips

1. **Caching**: Weather data is cached for 1 hour
2. **API Limits**: Use specific location names for faster lookup
3. **Async Processing**: Agent runs asynchronously for smooth UI

## Future Enhancements

- [ ] Traffic data integration
- [ ] Public transport schedules
- [ ] Historical weather analysis
- [ ] Cost comparison (fuel vs transit)
- [ ] Carbon footprint calculator
- [ ] Multi-leg commute planning
- [ ] Commute history and favorites

## License

This project uses Google Cloud SDKs and is provided as-is for educational purposes.

## Support

For issues:
1. Check the troubleshooting section
2. Verify API keys are correctly set
3. Review error messages in the browser console
4. Ensure all packages are installed: `pip install -r requirements.txt`

---

**Happy Commuting! 🚗🚂🏠**
