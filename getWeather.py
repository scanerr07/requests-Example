import requests

city = input("Enter your city name: ")
API_key = '514cf4fd6b2576edd5aa1655fc82b5cd'
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}&units=metric"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
print("Weather is " , data['weather'][0]['description']) #Açıklama
print("Current Temperature " , data['main']['temp'])