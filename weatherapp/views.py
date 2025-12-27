from django.shortcuts import render
import requests
import datetime

def weather(request):
    weather_data = None
    error = None
    image_url = None  # <-- ensure defined

    if request.method == "POST":
        city = request.POST.get("city")

        api_key = "781c906d8b4d4356bba87efc769eade0"
        weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(weather_url)

        # Google Custom Search
        key = 'AIzaSyAR-WDifuOTkDWmSUQYcG1wmB6QGOwIqMg'
        search_engine_id = '208fc524892674dc6'
        query = f"{city} 1920x1080"

        google_url = f"https://www.googleapis.com/customsearch/v1?q={query}&key={key}&cx={search_engine_id}&searchType=image"

        try:
            data_info = requests.get(google_url).json()
            search_items = data_info.get("items", [])

            if search_items:
                image_url = search_items[0]['link']  # use first image
        except:
            image_url = None

        # Weather response
        if response.status_code == 200:
            data = response.json()

            weather_data = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"],
                "day": datetime.date.today()
            }

        else:
            error = "City not found. Please enter a valid city."

    return render(request, "weather.html", {
        "weather_data": weather_data,
        "error": error,
        "image_url": image_url
    })
