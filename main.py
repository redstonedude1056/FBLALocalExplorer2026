import lib
from time import sleep
import random #im feeling random today
import os
import streamlit as st
from supabase import create_client

if "supabase" not in st.session_state:
    st.session_state.supabase = create_client(
        st.secrets["connections"]["supabase"]["SUPABASE_URL"],
        st.secrets["connections"]["supabase"]["SUPABASE_KEY"]
    )

supabase = st.session_state.supabase
st.write("Supabase connection initialized!")


# hiya
st.write("Welcome to our FBLA team's Interactive Program:")
st.write("Created by Chand, Beck, and Benji:")
st.write("Drumroll please.....")
st.write("The Q/A Interactive Game!")
st.write("So the way this is going to work is going to be fun.")
st.write("So theres going to a small monetary system called LOCATION COINS!")
st.write("You can gain these from answering questions truthfully about places you've been.")
st.write("But that's enough of your time, let's ask some questions from you.")

#VARIABLES AND INITIALIZERS
if "player" not in st.session_state: #had to watch a youtube video on this
    st.session_state.player = lib.Player()
player = st.session_state.player

lib.osinit()
parkNames = [] #stores park names
playerLoadLoopBool = True
while playerLoadLoopBool == True:
    playerLoadString = st.radio(
    "Have you already made an account?",
    ["Yes", "No"]
    )
    if (playerLoadString == "Yes"):
        st.write("Welcome back!")
        sleep(1)
        loaded = lib.playerLoad(player)
        if loaded == True:
            st.write("Loading your account...")
            sleep(2)
            st.write(f"First of all, your account name: {player.name}.")
            sleep(1)
            st.write(f"Your achievement(s): {player.achievements}.")
            sleep(1)
            st.write(f"Here's how many LOCATION COINS you have: {player.LOCATION_COINS}.")
            sleep(1)
            st.write("")
            st.write("")
            st.write("Heres a quick random line for you:")
            sleep(1)
            spicerUpper = random.randint(1, 3)
            if spicerUpper == 1:
                st.write("So, have you been to any new places?")
            if spicerUpper == 2:
                st.write("Any reccomendations or bugs you've found? Email them to redstonedude1056@gmail.com")
            if spicerUpper == 3:
                st.write("If you find any parks that arent covered in this program in you zip code, then don't tell anyone.")
            sleep(2)
            st.write("Loading game...")
            sleep(3)
            playerLoadLoopBool = False
        elif loaded == False:
            playerLoadLoopBool = True

    elif playerLoadString == "No":
        player.name = str(st.text_input("Name:"))
        filename = f"assets/user/runtime/{player.name}.fblasave"

        if os.path.exists(filename):
            st.write("Sorry, that username is already taken. Try another one!")
        else:
            st.write("Okay, you'll start fresh then!")
            sleep(1)
            st.write("Loading game...")
            sleep(3)
            break

    else:
        st.write("Your reponse wasn't recognized. Enter Y for yes and N for no.")


#MAIN LOOP
st.write("")
st.write("")
st.write("")
st.write("")
st.write("")

zipCodeBool = False
while zipCodeBool == False:
    #zipcode interactable thingy
    zipcode = st.text_input("Enter ZIP:")
    st.write("Loading...")
    st.write("")

    #source 1
    location = lib.getLocation(zipcode, lib.api_key)

    if location: #lil snippet from github
        latitude, longitude = location

        places = lib.get_places(latitude, longitude)

        for place in places["features"]:
            name = place["properties"].get("name")

            if name:
                parkNames.append(name)

    else:
        st.write("The ZIP code you entered is invalid.")


    if len(parkNames) < 10:
        st.write("Not enough parks found for this ZIP code.")
        sleep(1)
        st.write("Try again later.")
        sleep(2)
    else:
        randomPark = random.sample(parkNames, 10)
        zipCodeBool = True;

st.write("Done!")
sleep(1)
            

#new code goes here after snippet
st.write("Thank you for answering truthfully!")
sleep(1)
lib.locationCoinAdder(player, 5)
sleep(3)

receivedInput1 = lib.askDecision(randomPark[0])

if receivedInput1.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput1.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[0]}.")
    sleep(2)

receivedInput2 = lib.askDecision(randomPark[1])

if receivedInput2.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput2.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[1]}.")
    sleep(2)

receivedInput3 = lib.askDecision(randomPark[2])
    
if receivedInput3.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput3.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[2]}.")
    sleep(2)

receivedInput4 = lib.askDecision(randomPark[3])
        
if receivedInput4.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput4.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[3]}.")
    sleep(2)

receivedInput5 = lib.askDecision(randomPark[4])
            
if receivedInput5.upper() == "Y":
    st.write("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput5.upper() == "N":
    st.write("Okay, that's still good.")
    sleep(0.7)
    st.write(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[4]}.")
    sleep(2)

st.write("Based on your choices, our program has decided 5 parks you may want to visit.")
sleep(1)
st.write("DRUMROLL PLEASE......")
sleep(2)
st.write(f"And the parks are: {randomPark[5]}, {randomPark[6]}, {randomPark[7]}, {randomPark[8]}, {randomPark[9]}")
sleep(5)
st.write(f"Your Location Coin Score: {player.LOCATION_COINS}")

if "Exclusive Traveler" not in player.achievements:
    if player.LOCATION_COINS >= 25:
        st.write("Wow, it looks like you've been to a lot of places!")
        lib.achievmentAwarder(player, "Exclusive Traveler", "An award for going to a crazy amount of places!")
        sleep(1)

if "Pity" not in player.achievements:
    if player.LOCATION_COINS <= 5:
        lib.achievmentAwarder(player, "Pity", "An award for going to...      ...nowhere.")
        sleep(1)

lib.playerSave(player)
st.write("")
st.write("")
sleep(3)
st.write("And that's it, see you next double-click!")
sleep(2)
input("Press Enter to exit... ")

#AND MY BIBLIOGRAPY (because i keep stealing from websites :) )
#https://apidocs.geoapify.com/docs/geocoding                   SOURCE 1
#https://apidocs.geoapify.com/docs/places                      SOURCE 2
#https://requests.readthedocs.io/en/latest/user/quickstart     SOURCE 3
