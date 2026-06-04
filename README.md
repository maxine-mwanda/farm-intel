# Farm Intel

A farm intelligence tool built on the [WeatherAI API](https://weather-ai.co). Get real-time weather forecasts with AI summaries and run computer vision tree canopy analysis on drone/aerial/satellite images.

## Features

- **Weather Forecast** — current conditions, 7-day outlook, AI-generated agronomic summary (Gemini)
- **Tree Analysis** — upload a farm image to count trees, assess canopy health, and get Gemini-powered observations and recommendations
- GPS auto-detect for location
- Metric / imperial toggle

## Local Setup

**Requirements**: Python 3.10+

```bash
git clone https://github.com/YOUR_USERNAME/farm-intel.git
cd farm-intel

pip install -r requirements.txt

export WEATHERAI_API_KEY=wai_your_key_here

uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000)

Get your API key at [weather-ai.co](https://weather-ai.co) → Dashboard → API Keys.

