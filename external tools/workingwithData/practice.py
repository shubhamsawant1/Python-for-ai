import requests
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# get Paris weather for past week
def get_weather_data(latitude,  longitude):
          
    url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}"
            f"?&longitude={longitude}"
            f"&start_date={start_date}"
            f"&end_date={end_date}"
            f"daily=temperature_2m_max,temperature_2m_min"
          )
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    return response.json()

paris_data = get_weather_data(48.85, 2.35)
london_data = get_weather_data(51.51, -0.13)
import pandas as pd

daily_data = paris_data['daily']
print(daily_data)

df = pd.DataFrame({'date': daily_data['time'],
                   'max temperature': daily_data['temperature_2m_max'],
                    'min temperature': daily_data['temperature_2m_min']})

print(df)

print(type(df['date'][0])) # check the type of the first element in the date column

df['date'] = pd.to_datetime(df['date']) # convert the date column to datetime format 

print(df)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temperature'],
         marker='o', label='max_temperature')

plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('Paris_weather_past_week.png')
plt.show()

