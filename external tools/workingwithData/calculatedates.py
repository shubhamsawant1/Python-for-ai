import requests 
from datetime import datetime, timedelta 

# calculate dates 

# > datetime = represent a date and time 
# > timedelta = represent a duration, the difference between two dates or times

today = datetime.now()

print("Today's date:", today)

week_ago = today - timedelta(days=7)
print("Date a week ago Last saturday:", week_ago)