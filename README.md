# Weather Dashboard

A beautiful weather dashboard built with Python and Streamlit that displays current weather conditions and 5-day forecasts for any city.

## Features

- 🌡️ Current weather information (temperature, humidity, pressure, description)
- 📅 5-day weather forecast with interactive charts
- 🎨 Clean, modern Streamlit interface
- 🔒 Secure API key management using environment variables

## Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd Davids-Weather-Dashboard
```

### 2. Create and activate virtual environment
```bash
python3 -m venv weather_env
source weather_env/bin/activate  # On Linux/Mac
# or
# weather_env\Scripts\activate  # On Windows
```

### 3. Install dependencies
```bash
pip install streamlit requests python-dotenv pandas
```

### 4. Set up your API key
1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Create a `.env` file in the project root:
```bash
OPENWEATHER_API_KEY=your_api_key_here
```

### 5. Run the dashboard
```bash
streamlit run src/dashboard.py
```

## Project Structure

```
Davids-Weather-Dashboard/
├── .env                    # API key (not committed to git)
├── .gitignore             # Git ignore file
├── README.md              # This file
├── src/
│   ├── dashboard.py       # Main Streamlit dashboard
│   └── weather_api.py     # Weather API client class
└── weather_env/           # Virtual environment
```

## Security

- API keys are stored in `.env` file (not committed to git)
- `.gitignore` excludes sensitive files and Python cache
- Environment variables are loaded securely

## Usage

1. Enter a city name in the text input
2. Click "Get Weather" to fetch current conditions
3. View the 5-day forecast chart
4. Explore detailed weather data

## Technologies Used

- **Python 3.x**
- **Streamlit** - Web dashboard framework
- **OpenWeatherMap API** - Weather data
- **Pandas** - Data manipulation and charts
- **Requests** - HTTP API calls

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the [MIT License](LICENSE).
