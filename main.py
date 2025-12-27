import re
import random
from datetime import datetime
from colorama import Fore, init
import colorama


colorama.init(autoreset=True)



destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]

weather_data = {
    "paris": "Sunny, 22°C",
    "tokyo": "Cloudy, 18°C",
    "new york": "Rainy, 15°C",
    "bali": "Hot and Sunny, 30°C"
}

time_zones = {
    "paris": 1,
    "tokyo": 9,
    "new york": -4,
    "bali": 8
}

travel_news = [
    "New visa-free travel announced for several countries!",
    "Airlines introduce discounts for early bookings.",
    "Top 10 travel destinations revealed for this year."
]


user_memory = {
    "name": None,
    "last_destination": None
}


def normalize_input(text):
    """Normalize input using regex (basic NLP preparation)"""
    return re.sub(r"\s+", " ", text.strip().lower())


def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    preference = normalize_input(input(Fore.YELLOW + "You: "))

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        user_memory["last_destination"] = suggestion

        print(Fore.GREEN + f"TravelBot: How about visiting {suggestion}?")
        answer = normalize_input(input(Fore.YELLOW + "Do you like it? (yes/no): "))

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Great choice! Enjoy your trip to {suggestion} ✈️")
        elif answer == "no":
            print(Fore.RED + "TravelBot: No worries, let me try again.")
            recommend()
        else:
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()
    else:
        print(Fore.RED + "TravelBot: Please choose beaches, mountains, or cities.")
        recommend()

def packing_tips():
    print(Fore.CYAN + "TravelBot: Where are you going?")
    location = normalize_input(input(Fore.YELLOW + "You: "))

    print(Fore.CYAN + "TravelBot: How many days?")
    days = int(input(Fore.YELLOW + "You: "))

    print(Fore.GREEN + f"\nPacking tips for {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes")
    print(Fore.GREEN + "- Bring chargers and adapters")
    print(Fore.GREEN + "- Carry essential documents")
    print(Fore.GREEN + "- Check the weather before leaving")

def tell_joke():
    print(Fore.MAGENTA + f"TravelBot: {random.choice(jokes)} ")

def weather_info():
    print(Fore.CYAN + "TravelBot: Which city?")
    city = normalize_input(input(Fore.YELLOW + "You: "))

    if city in weather_data:
        print(Fore.GREEN + f"TravelBot: Weather in {city.title()} → {weather_data[city]}")
    else:
        print(Fore.RED + "TravelBot: Sorry, I don't have weather data for that city.")

def local_time():
    print(Fore.CYAN + "TravelBot: Which city?")
    city = normalize_input(input(Fore.YELLOW + "You: "))

    if city in time_zones:
        utc_hour = datetime.utcnow().hour
        local_hour = (utc_hour + time_zones[city]) % 24
        print(Fore.GREEN + f"TravelBot: Local time in {city.title()} is {local_hour}:00")
    else:
        print(Fore.RED + "TravelBot: I can't find the time for that city.")

def travel_news_update():
    print(Fore.BLUE + f"TravelBot News: {random.choice(travel_news)} ")

def show_help():
    print(Fore.CYAN + """
Available commands:
- recommend / suggest → Travel recommendations
- pack / packing → Packing tips
- weather → Weather information
- time → Local time in cities
- news → Travel news
- joke → Hear a joke
- exit / bye → End chat
""")



def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot , Your travel assistant.")
    name = input(Fore.YELLOW + "Your Name: ")
    user_memory["name"] = name

    print(Fore.GREEN + f"Nice to meet you, {name}!")
    show_help()

    while True:
        user_input = normalize_input(input(Fore.YELLOW + f"{name}: "))

        if re.search(r"recommend|suggest", user_input):
            recommend()
        elif re.search(r"pack", user_input):
            packing_tips()
        elif re.search(r"joke|funny", user_input):
            tell_joke()
        elif re.search(r"weather", user_input):
            weather_info()
        elif re.search(r"time", user_input):
            local_time()
        elif re.search(r"news", user_input):
            travel_news_update()
        elif re.search(r"help", user_input):
            show_help()
        elif re.search(r"exit|bye", user_input):
            print(Fore.CYAN + "TravelBot: Safe travels! Goodbye ")
            break
        else:
            print(Fore.RED + "TravelBot: I didn't understand that. Try typing 'help'.")



if __name__ == "__main__":
    chat()
