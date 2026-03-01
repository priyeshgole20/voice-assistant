from tkinter import *
import numpy as np
import cv2
import PIL.Image, PIL.ImageTk
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import random
import smtplib
import pyowm
from PIL import Image
import requests
import threading
import pywhatkit

# Function to get the location using IP
def get_location():
    try:
        ip_request = requests.get('https://get.geojs.io/v1/ip.json')
        my_ip = ip_request.json()['ip']
        geo_request = requests.get(f'https://get.geojs.io/v1/ip/geo/{my_ip}.json')
        geo_data = geo_request.json()
        return geo_data['city']
    except Exception as e:
        return "Unknown Location"

# Email dictionary (replace with valid name and email IDs)
email_dict = {'priyesh': 'priyeshgole20@gmail.com'}

# Text-to-speech setup
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# Tkinter window setup
window = Tk()
var = StringVar()
var1 = StringVar()

def speak(audio):
    """Function to convert text to speech."""
    engine.say(audio)
    engine.runAndWait()

def sendemail(to, content):
    """Function to send an email."""
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('priyeshgole20@gmail.com', 'qpgt bqtc bktn xxdv')  # Replace with your actual app password
        server.sendmail('priyeshgole20@gmail.com', to, content)
        server.close()
        speak("Email has been sent!")
    except Exception as e:
        speak("Sorry, I was unable to send the email.")

def wishme():
    """Function to wish based on the current time."""
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        var.set("Good Morning Sir")
        window.update()
        speak("Good Morning Sir!")
    elif hour < 18:
        var.set("Good Afternoon Sir!")
        window.update()
        speak("Good Afternoon Sir!")
    else:
        var.set("Good Evening Sir")
        window.update()
        speak("Good Evening Sir!")
    speak("Myself Ruby! How may I help you, sir?")

def takeCommand():
    """Function to take voice input from the user."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        var.set("Listening...")
        window.update()
        r.adjust_for_ambient_noise(source)  # Automatically adjust for noise
        r.energy_threshold = 300  # Adjust microphone sensitivity
        r.pause_threshold = 1  # How long the pause before recognizer completes
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)  # 5 seconds timeout
            var.set("Recognizing...")
            window.update()
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}")
            var1.set(query)
            window.update()
            return query.lower()  # Ensure query is in lowercase for easier command matching
        except sr.WaitTimeoutError:
            var.set("Listening timed out, please try again.")
            window.update()
            speak("Listening timed out, please try again.")
            return "None"
        except sr.UnknownValueError:
            var.set("Sorry, I didn't catch that. Could you please repeat?")
            window.update()
            speak("Sorry, I didn't catch that. Could you please repeat?")
            return "None"
        except sr.RequestError:
            var.set("Sorry, I couldn't reach the speech recognition service. Check your internet connection.")
            window.update()
            speak("Sorry, I couldn't reach the speech recognition service. Please check your internet connection.")
            return "None"

# Google search function
def searchGoogle(query):
    if "google" in query:
        import wikipedia as googleScrap
        query = query.replace("jarvis", "")
        query = query.replace("google search", "")
        query = query.replace("google", "")
        speak("This is what I found on Google")
        try:
            pywhatkit.search(query)
            result = googleScrap.summary(query, 1)
            speak(result)
        except:
            speak("No speakable output available")

# YouTube search function
def searchYoutube(query):
    if "youtube" in query:
        speak("This is what I found for your search!")
        query = query.replace("youtube search", "")
        query = query.replace("youtube", "")
        query = query.replace("jarvis", "")
        web = "https://www.youtube.com/results?search_query=" + query
        webbrowser.open(web)
        pywhatkit.playonyt(query)
        speak("Done, Sir")

def handle_commands():
    """Main function to handle commands."""
    wishme()
    while True:
        city = get_location()
        if city == "Unknown Location":
            var.set("Could not fetch location.")
            window.update()
            speak("Sorry, I couldn't fetch your location.")
        else:
            var.set(f"You are in {city}")
            window.update()
            speak(f"You are in {city}.")
        
        query = takeCommand()

        if 'exit' in query:
            var.set("Goodbye, sir.")
            window.update()
            speak("Goodbye, sir.")
            break

        elif 'wikipedia' in query:
            if 'open wikipedia' in query:
                webbrowser.open('wikipedia.com')
            else:
                try:
                    speak("Searching Wikipedia...")
                    query = query.replace("wikipedia", "")
                    results = wikipedia.summary(query, sentences=2)
                    var.set(results)
                    window.update()
                    speak(f"According to Wikipedia: {results}")
                except Exception as e:
                    var.set("Sorry, no results found.")
                    window.update()
                    speak("Sorry, no results found.")

        elif 'open youtube' in query:
            var.set('Opening YouTube')
            window.update()
            speak('Opening YouTube')
            webbrowser.open("youtube.com")

        elif 'the time' in query:
            strtime = datetime.datetime.now().strftime("%H:%M:%S")
            var.set(f"The time is {strtime}")
            window.update()
            speak(f"The time is {strtime}")

        elif 'email' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = 'omkarkalvitkar189@gmail.com'  # Directly use the desired recipient's email
                sendemail(to, content)
            except Exception as e:
                speak("Sorry, I couldn't send the email.")

        elif "google" in query:
            searchGoogle(query)

        elif "youtube" in query:
            searchYoutube(query)

def start_play():
    """Starts the command handling in a new thread."""
    thread = threading.Thread(target=handle_commands)
    thread.start()

def update_gif(ind):
    """Function to update GIF animation."""    
    frame = frames[ind % 100]
    ind += 1
    label.configure(image=frame)
    window.after(100, update_gif, ind)

# GUI Setup
label2 = Label(window, textvariable=var1, bg='#FAB60C')
label2.config(font=("Courier", 20))
var1.set('User Said:')
label2.pack()

label1 = Label(window, textvariable=var, bg='#ADD8E6')
label1.config(font=("Courier", 20))
var.set('Welcome')
label1.pack()

frames = [PhotoImage(file='assist.gif', format=f'gif -index {i}') for i in range(100)]
window.title('RUBY')

label = Label(window, width=500, height=500)
label.pack()
window.after(0, update_gif, 0)

# Buttons
btn0 = Button(text='WISH ME', width=20, command=wishme, bg='#5C85FB')
btn0.config(font=("Courier", 12))
btn0.pack()

btn1 = Button(text='START', width=20, command=start_play, bg='#5C85FB')
btn1.config(font=("Courier", 12))
btn1.pack()

btn2 = Button(text='EXIT', width=20, command=window.destroy, bg='#5C85FB')
btn2.config(font=("Courier", 12))
btn2.pack()

window.mainloop()

