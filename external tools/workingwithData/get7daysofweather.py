# get 7 days of weather data 
# the open-meteo API can give us historical data
import requests
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# get Paris weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=16.664717&longitude=74.288524&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)

data = response.json()

print(data)

# now let's organize this data:

import pandas as pd

# Extract the daily data 
daily_data = data['daily']

# create a DataFrame
df = pd.DataFrame({
  'date': daily_data['time'],
  'max_temp': daily_data['temperature_2m_max'],
  'min_temp': daily_data['temperature_2m_min']
})

# convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])

print(df)

# Visualize the data using matplotlib
# create a simple line chart: 
import matplotlib.pyplot as plt

# create the plot
plt.figure(figsize=(10 , 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')

# add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Gokul Shirgaon Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

#Save the plot as an image file
plt.savefig('Gokul_Shirgaon_weather_past_7_days.png')
plt.show()

# save to CSV
import os

# create a data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# save to CSV
df.to_csv('data/Gokul_Shirgaon_weather_past_7_days.csv', index=False)
print("Data saved to data/Gokul_Shirgaon_weather_past_7_days.csv")