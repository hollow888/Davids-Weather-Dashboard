import streamlit as st
from weather_api import WeatherAPI
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def main():
    st.title("Weather Dashboard")
    
    # Get API key from environment variable
    api_key = os.getenv('OPENWEATHER_API_KEY')
    
    if not api_key:
        st.error("API key not found. Please check your .env file.")
        return
    
    weather = WeatherAPI(api_key)

    city = st.text_input("Enter a city: ")
    if st.button("Get Weather"):
        weather_data = weather.get_weather(city)
        
        if weather_data:
            st.subheader(f"Weather in {city}:")  
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"Temperature: {weather_data['main']['temp']}°C")
                st.write(f"Description: {weather_data['weather'][0]['description']}")
            with col2:
                st.write(f"Humidity: {weather_data['main']['humidity']}%")
                st.write(f"Pressure: {weather_data['main']['pressure']}hPa")
            
            st.subheader("Forecast")
            forecast_data = weather.get_forecast(city)
            if forecast_data:
                st.subheader(f" 5-Day Forecast for {city}")
                
                # Create a proper DataFrame for the chart
                import pandas as pd
                
                # Extract and format the data properly
                chart_data = []
                for day in forecast_data:
                    date_obj = datetime.strptime(day['date'], '%Y-%m-%d')
                    short_date = date_obj.strftime('%a')  # Mon, Tue, Wed, etc.
                    chart_data.append({
                        'Day': short_date,
                        'Temperature (°C)': float(day['temp'])  # Ensure it's a number
                    })
                
                # Create DataFrame
                df = pd.DataFrame(chart_data)
                
                # Set the index to the Day column for proper X-axis labeling
                df.set_index('Day', inplace=True)
                
                # Display the chart
                st.line_chart(df)
                
                # Also show the raw data for verification
                st.subheader("📋 Raw Forecast Data")
                st.dataframe(df)
                
            else:
                st.error("Failed to fetch forecast data.")
        else:
            st.error("Failed to fetch weather data.")

if __name__ == "__main__":
    main()