import requests

API_KEY = '629d898e8e0fb34c997ff0d9e9db2814' #API key from openweatherAPI 
BASE_URL = 'https://api.openweathermap.org/data/2.5/weather' # Base URL to fetch weather 
favourite_cities = []

def get_weather(city):

    """
    Fetches current weather details for a given city using the OpenWeather API.

    {"coord":{"lon":-0.1257,"lat":51.5085},"weather":[{"id":801,"main":"Clouds","description":"few clouds","icon":"02n"}],
    "base":"stations","main":{"temp":6.17,"feels_like":3.52,"temp_min":5.57,"temp_max":6.98,"pressure":1011,"humidity":86,"sea_level":1011,
    "grnd_level":1007},"visibility":10000,"wind":{"speed":3.6,"deg":240},"clouds":{"all":20},"dt":1763488219,"sys":
    {"type":2,"id":2091269,"country":"GB","sunrise":1763450632,"sunset":1763482068},"timezone":0,"id":2643743,"name":"London","cod":200}

    london as an sample json
    """
    params = {'q': city, 'appid': API_KEY, 'units': 'metric'}
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        return {
            'city': data['name'],
            'temp': data['main']['temp'],
            'desc': data['weather'][0]['description'],
            'humidity': data['main']['humidity']
        }
    else:
        print(f"Error: Could not fetch data for {city}")
        return None

def add_favourite(city):

    """
    Adds a city to the favourites list, ensuring the limit of 3.
    """
    if len(favourite_cities) >= 3:
        print("Favourites list is full please remove a city first.")
    elif city in favourite_cities:
        print("City already in favourites.")
    else:
        favourite_cities.append(city)
        print(f"{city} added to favourites.")

def remove_favourite(city):
    """
    Removes a city from the favourites list.
    """
    if city in favourite_cities:
        favourite_cities.remove(city)
        print(f"{city} removed from favourites.")
    else:
        print("City not found in favourites.")

def list_favourites():
    """
    Lists all favourite cities with their current weather details.
    """
    print("\nFavourite Cities and their Weather:")
    for city in favourite_cities:
        details = get_weather(city)
        if details:
            print(f"{details['city']}: {details['temp']}°C, "
                  f"{details['desc']}, Humidity: {details['humidity']}%")
        else:
            print(f"{city}: Data not available.")

def main():
    while True:
        print("\n--- Weather Application Menu ---")
        print("1. Search city weather")
        print("2. Add city to favourites")
        print("3. Remove city from favourites")
        print("4. List favourite cities")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            city = input("Enter city name: ")
            details = get_weather(city)
            if details:
                print(f"\nWeather in {details['city']}:")
                print(f"Temperature: {details['temp']}°C")
                print(f"Description: {details['desc']}")
                print(f"Humidity: {details['humidity']}%")
        elif choice == '2':
            city = input("Enter city name to add: ")
            add_favourite(city)
        elif choice == '3':
            city = input("Enter city name to remove: ")
            remove_favourite(city)
        elif choice == '4':
            list_favourites()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()
