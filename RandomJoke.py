import requests

while True:

    url = "https://official-joke-api.appspot.com/random_joke"

    response = requests.get(url)

    if response.status_code == 200:

        joke = response.json()

        print("\n========== RANDOM JOKE ==========")
        print("Setup    :", joke["setup"])
        print("Punchline:", joke["punchline"])
        print("=================================")

    else:
        print("Failed to fetch joke.")

    choice = input("\nDo you want another joke? (yes/no): ")

    if choice.lower() != "yes":
        print("\nThank you for using Joke Generator!")
        break