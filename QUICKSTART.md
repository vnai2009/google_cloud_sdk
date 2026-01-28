# 🚗 Quick Start Guide - Smart Commute Advisor

## 30-Second Setup

### Step 1: Get Your API Key (1 minute)
1. Go to https://aistudio.google.com
2. Click "Create API Key"
3. Copy the key

### Step 2: Start the App

**Option A: Windows Batch (Easiest)**
- Double-click `run_app.bat`
- Paste your API key when prompted
- Done! Browser opens automatically

**Option B: PowerShell**
```powershell
.\run_app.ps1
```

**Option C: Terminal (Any OS)**
```bash
pip install -r requirements.txt
streamlit run commute_advisor_app.py
```

### Step 3: Use the App
1. App opens in browser (http://localhost:8501)
2. Paste API key in sidebar
3. Enter your location
4. Enter destination
5. Click "Get Commute Recommendation"
6. View weather, map, and AI recommendation!

---

## What Happens Next

```
┌─────────────────────┐
│  You enter origin   │
│  and destination    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Real-time weather data is fetched  │
│  (Open-Meteo API - FREE)            │
└──────────┬──────────────────────────┘
           │
           ▼
┌──────────────────────────────┐
│  Google Maps shows your route │
└──────────┬───────────────────┘
           │
           ▼
┌────────────────────────────────────┐
│  Gemini AI analyzes:               │
│  • Weather conditions              │
│  • Travel time estimates           │
│  • Safety factors                  │
└──────────┬───────────────────────┘
           │
           ▼
┌────────────────────────────────┐
│  Recommendation displayed:      │
│  🚗 Drive  🚂 Train  🏠 Work Home │
└────────────────────────────────┘
```

---

## Features at a Glance

### 🎯 Main Features

| Feature | What It Does |
|---------|-------------|
| 🌤️ Weather | Real-time temperature, humidity, wind |
| 📍 Route Map | Visual map of your commute route |
| 🤖 AI Analysis | Gemini recommends best commute method |
| 📊 Comparison | Compare weather between locations |

### Recommendation Logic

**🚗 Drive** - Recommended when:
- ✅ Clear or partly cloudy weather
- ✅ Low wind speeds
- ✅ Good visibility

**🚂 Train** - Recommended when:
- ✅ Rainy or overcast
- ✅ Traffic expected
- ✅ Want to avoid driving stress

**🏠 Work from Home** - Recommended when:
- ✅ Heavy rain, snow, thunderstorm
- ✅ Extreme weather conditions
- ✅ Important meetings (focus time)

---

## Troubleshooting

### "Streamlit not found"
```bash
pip install streamlit
```

### "API Key invalid"
- Get a new one at https://aistudio.google.com
- Make sure to copy the entire key
- No spaces before/after

### "Location not found"
- Use full location names: "Melbourne CBD" instead of "Mel"
- Try city name + state: "Sydney NSW"

### App runs slowly first time
- ✅ Normal - API calls and model loading
- ✓ Subsequent runs are much faster (cached)

---

## Next Steps

1. ✅ Install and run the app
2. ✅ Try different locations
3. ✅ Compare weather between cities
4. ✅ Check recommendations for different weather
5. ✅ Bookmark http://localhost:8501

---

## Environment Variables (Optional)

Instead of entering API key in app, you can set:

**Windows PowerShell:**
```powershell
$env:GOOGLE_API_KEY = "your-api-key-here"
```

**Windows Command Prompt:**
```cmd
set GOOGLE_API_KEY=your-api-key-here
```

**Linux/Mac:**
```bash
export GOOGLE_API_KEY="your-api-key-here"
```

Then API key is auto-loaded when app starts!

---

## System Requirements

- Windows 10+, macOS 10.14+, or Linux
- Python 3.9+
- 50MB disk space
- Internet connection (for APIs)

---

## API Credits

| API | Usage | Cost |
|-----|-------|------|
| Google Gemini | AI Recommendations | Free tier available |
| Open-Meteo | Weather Data | **FREE** ✅ |
| Google Maps | Route Display | Free tier available |

---

## Need Help?

1. Check README.md for detailed docs
2. Review error messages in browser
3. Ensure all packages installed: `pip install -r requirements.txt`
4. Try different location names
5. Clear browser cache and reload

---

**Happy Commuting! 🚗🚂🏠**

Made with ❤️ using Google Cloud SDKs
