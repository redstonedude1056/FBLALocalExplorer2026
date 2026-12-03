from time import sleep
import requests
import os



#cool utility library i made :)

#os stuff
def osinit():
    os.makedirs("assets", exist_ok=True)
    os.makedirs("assets/user", exist_ok=True)
    os.makedirs("assets/user/runtime", exist_ok=True)

#geoapify stuff
api_key = "34ea44cc4acf4e3994c46db413597406" #HEY! dont steal this please.
api_url = "https://api.geoapify.com/v2/places" #geopapify api link

def get_places(latitude, longitude):
    parameters = {
        "categories": "leisure.park",
        "filter": f"circle:{longitude},{latitude},5000",
        "limit": 50,
        "apiKey": api_key
    } #sources 2 and 3

    response = requests.get(api_url, params=parameters)
    data = response.json()

    return data

#PLAYER CLASS
class Player:
    def __init__(self):
        self.name = ""
        self.achievements = []
        self.LOCATION_COINS = 0

def playerLoad(player):
    nameInput = input("What is the name of your account? ")
    filename = f"assets/user/runtime/{nameInput}.fblasave"
    

    try:
        with open(filename, "r") as f:
            saveFile = f.read()
    except Exception:
            print("Your account wasn't found, create a new account please.")
            sleep(1)
            return False

    readable = saveFile.split("|")

    try:
        player.name = readable[0]
        player.LOCATION_COINS = int(readable[1])
        player.achievements.extend(readable[2:])
    except Exception:
        print("There was an error in the files save formatting.")
        return False

    return True

def locationCoinAdder(player, amount):
    print(f"+{amount} LOCATION COINS!")
    sleep(1)
    player.LOCATION_COINS += amount
    print(f"Current locations coins: {player.LOCATION_COINS}")
    sleep(1)

def achievmentAwarder(player, name, description):
    print("+1 ACHIEVMENT!")
    player.achievements.append(name)
    sleep(1)
    print(f"Achievment Name: {str(name)}")
    sleep(0.7)
    print(f"Achievment Description: {str(description)}")
    sleep(2)
    print("")

def playerSave(player):
    filename = f"assets/user/runtime/{player.name}.fblasave"

    with open(filename, "w") as f:
        f.write(f"{player.name}|{player.LOCATION_COINS}|")
        f.write("|".join(player.achievements))

    print("Saved!")
    sleep(1)

def greet():
    print("Welcome to our FBLA team's Interactive Program:")
    sleep(1)
    print("Created by Chand, Beck, and Benji:")
    sleep(0.8)
    print("Drumroll please.....")
    sleep(1.15)
    print("The Q/A Interactive Game!")
    sleep(2)
    print("")
    print("So the way this is going to work is going to be fun.")
    sleep(2)
    print("")
    print("So theres going to a small monetary system called LOCATION COINS!")
    sleep(1.5)
    print("You can gain these from answering questions truthfully about places you've been.")
    sleep(1.5)
    print("But that's enough of your time, let's ask some questions from you.")
    sleep(2)

def getLocation(zipcode, api_key): #source 2
    url = "https://api.geoapify.com/v1/geocode/search"

    stuff = {
        "postcode": zipcode,
        "country": "United States",
        "format": "json",
        "apiKey": api_key
    }

    response = requests.get(url, params=stuff)
    data = response.json()

    if data["results"]:
        latitude = data["results"][0]["lat"]
        longitude = data["results"][0]["lon"]

        return latitude, longitude

    return None

#Q/A part
def askDecision(choice1):
    print("") #newline
    
    print("Back to you, now.")
    sleep(0.7)
    print("Answer these questions truthfully as well.")
    sleep(2)

    print(f"Have you ever been to {choice1} (y/n)?")
    returnInput = str(input(">> "))

    return returnInput
