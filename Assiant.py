from tkinter import *
import numpy as np
import cv2
import PIL.Image, PIL.ImageTk
import pyjokes
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import random
import smtplib
from PIL import Image
import threading
import pywhatkit

# Email dictionary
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
    engine.say(audio)
    engine.runAndWait()

def sendemail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('priyeshgole20@gmail.com', 'qpgt bqtc bktn xxdv')  # Replace with your app password
        server.sendmail('priyeshgole20@gmail.com', to, content)
        server.close()
        speak("Email has been sent!")
    except Exception:
        speak("Sorry, I was unable to send the email.")

def send_whatsapp_message(number, message):
    try:
        pywhatkit.sendwhatmsg_instantly(f"+{number}", message)
        speak("WhatsApp message has been sent!")
    except Exception as e:
        speak(f"Sorry, I was unable to send the WhatsApp message. Error: {str(e)}")

def wishme():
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
    r = sr.Recognizer()
    with sr.Microphone() as source:
        var.set("Listening...")
        window.update()
        r.adjust_for_ambient_noise(source)
        r.energy_threshold = 300
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            var.set("Recognizing...")
            window.update()
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}")
            var1.set(query)
            window.update()
            return query.lower()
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

def searchGoogle(query):
    if "google" in query:
        import wikipedia as googleScrap
        query = query.replace("jarvis", "").replace("google search", "").replace("google", "")
        speak("This is what I found on Google")
        try:
            pywhatkit.search(query)
            result = googleScrap.summary(query, 1)
            speak(result)
        except:
            speak("No speakable output available")

def searchYoutube(query):
    if "youtube" in query:
        speak("This is what I found for your search!")
        query = query.replace("youtube search", "").replace("youtube", "").replace("jarvis", "")
        web = "https://www.youtube.com/results?search_query=" + query
        webbrowser.open(web)
        pywhatkit.playonyt(query)
        speak("Done, Sir")

def open_camera():
    speak("Opening the camera")
    os.system("start microsoft.windows.camera:")

def open_visual_studio():
    speak("Opening Visual Studio")
    os.startfile("C:\\Path\\To\\Your\\VisualStudio.exe")  # Update this path

def open_notepad():
    speak("Opening Notepad")
    os.startfile("notepad.exe")

def tell_joke():
    joke = pyjokes.get_joke()
    var.set(joke)
    window.update()
    speak(joke)

def who_made():
    var.set("I was Made By Priyesh And Areen")
``    window.update()
    speak("I was made By Priyesh And Areen")

def what_is_your_name():
    var.set("My name is Ruby.")
    window.update()
    speak("My name is Ruby.")

def explain_yourself():
    explanation = (
        "Hello! I'm Ruby, your friendly voice assistant. "
        "I can help you with voice commands, web searches, emails, WhatsApp messages, "
        "opening apps, and even telling jokes. "
        "I'm built using Python with libraries like pyttsx3, SpeechRecognition, and more!"
    )
    var.set(explanation)
    window.update()
    speak(explanation)

def handle_commands():
    wishme()
    while True:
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
                except Exception:
                    var.set("Sorry, no results found.")
                    window.update()
                    speak("Sorry, no results found.")

        elif 'open camera' in query:
            open_camera()

        elif 'open visual studio' in query:
            open_visual_studio()

        elif 'open notepad' in query:
            open_notepad()

        elif 'tell me a joke' in query:
            tell_joke()

        elif 'who made you' in query:
            who_made()

        elif 'what is your name' in query:
            what_is_your_name()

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
                to = 'omkarkalvitkar189@gmail.com'
                sendemail(to, content)
            except Exception:
                speak("Sorry, I couldn't send the email.")

        elif 'whatsapp' in query:
            try:
                speak("What message do you want to send?")
                message = takeCommand()
                recipient_number = "9326579484"
                send_whatsapp_message(recipient_number, message)
            except Exception:
                speak("Sorry, I couldn't send the WhatsApp message.")

        elif "google" in query:
            searchGoogle(query)

        elif "youtube" in query:
            searchYoutube(query)

        elif 'explain' in query:
            explain_yourself()

def start_play():
    thread = threading.Thread(target=handle_commands)
    thread.start()

def update_gif(ind):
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
