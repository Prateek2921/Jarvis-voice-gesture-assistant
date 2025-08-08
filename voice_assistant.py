import pyttsx3
import speech_recognition as sr
from dotenv import load_dotenv
import os
from datetime import datetime 
import webbrowser
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
import pythoncom   #to fix threading bugs sometimes
from app_launcher import launch_app

class VoiceAssistant: 
    #when i create a voice assistant , set up its voice
    def __init__(self):
        pythoncom.CoInitialize()
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)


    #this method will speak what i tell it to
    def speak(self , message):
        print('Assistant:', message)
        self.engine.say(message)
        self.engine.runAndWait()

    def listen(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print('listening... Say something:')
            audio = recognizer.listen(source)

        try:
            text =recognizer.recognize_google(audio)
            print('You said :' , text)
            return text
        
        except sr.UnknownValueError:
            print('Sorry , I could not understand what you said')
            return
        except sr.RequestError:
            print('could not request results . Check your internet.')
            return

    def reply(self , text):
        if not text:
            return
        
        text = text.lower() 
        print(f"[DEBUG] You said: {text}")
        
        if 'hello' in text :
            self.speak('Hello! How can I assist you today?')
        elif 'your name' in text:
            self.speak('I am Jarvis . How can I help you?')
        elif 'time' in text:
            from datetime import datetime
            current_time  = datetime.now().strftime('%H:%M')
            self.speak(f'the current time is {current_time}')
        elif 'date' in text:
            from datetime import datetime
            current_date = datetime.now().strftime('%Y-%m-%d')
            self.speak(f'todays date is {current_date}')
        elif 'bye' in text:
            self.speak('Goodbye! Have a great day!')
        elif 'open' in text:
            if 'youtube' in text:
                self.speak('Opening YouTube')
                webbrowser.open('https://www.youtube.com')
            elif 'google' in text:
                self.speak('Opening Google')
                webbrowser.open('https://www.google.com')
            elif 'github' in text:
                self.speak('Opening GitHub')
                webbrowser.open('https://www.github.com')
                
        
        elif "increase volume" in text or "volume up" in text:
            self.speak("Increasing volume")
            self.change_volume('up')
        elif "decrease volume" in text or "volume down" in text:
            self.speak("Decreasing volume")
            self.change_volume('down')
        elif "unmute" in text:
            self.speak("Unmuting volume")
            self.change_volume('unmute')
        elif "mute" in text:
            self.speak("Muting volume")
            self.change_volume('mute')
        elif "launch" in text :
            response = launch_app(text)
            self.speak(response)
        else:
            self.speak("I'm not sure how to help with that. Can you try asking something else?")
        
            
    def change_volume(self, action):
        pythoncom.CoInitialize()  # required for pycaw in threaded apps
        device = AudioUtilities.GetSpeakers()
        interface = device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))

        current = volume.GetMasterVolumeLevelScalar()  # ✅ Corrected casing

        if action == 'up':
            volume.SetMasterVolumeLevelScalar(min(current + 0.1, 1.0), None)
        elif action == 'down':
            volume.SetMasterVolumeLevelScalar(max(current - 0.1, 0.0), None)
        elif action == 'mute':
            volume.SetMute(1, None)
        elif action == 'unmute':
            volume.SetMute(0, None)
