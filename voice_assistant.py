import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechrecognition
import datetime #pip install datetime
import pyjokes #pip install pyjokes 0.6.0
import pywhatkit #pip install pywhatkit 5.4
import pyautogui #pip install pyautogui 0.9.54
import wikipedia #pip install wikipedia 1.4.0
import os #pip install Py-OS 1.0.0
import webbrowser #pip install webbrowser 0.6.0
import requests #pip install requests 2.32.3
from PIL import Image
import time 

try:
    response = requests.get("https://google.com")
    print("Connection successful:", response.status_code)
except requests.exceptions.RequestException as e:
    print("Connection error:", e)

engine = pyttsx3.init("sapi5")
voices = engine.getProperty('voices')
for i, voice in enumerate(voices):
    print(f"Voice Name: {voice.name}, Voice ID: {voice.id}")

listener = sr.Recognizer()
print("Recognizing...")
engine = pyttsx3.init("sapi5")
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 180)
print(voices[0].id)

def talk(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    try:
        with sr.Microphone() as source:
            print('listening...')
            talk('listening...')
            voice = listener.listen(source)
            print('Recognizing...')
            command = listener.recognize_google(voice)
            print(f'Recognized: {command}')
            command = command.lower()
            return command
    except sr.UnknownValueError:
        print("Speech recognition could not understand audio")
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
    return ""

def greeting():
    current_time = datetime.datetime.now()
    hour = current_time.hour
    if 3 <= hour < 12:
        print('Good Morning sir,')
        talk('Good Morning sir')
    elif 12 <= hour < 16:
        print('Good Afternoon sir')
        talk('Good Afternoon sir')
    else:
        print('Good Evening sir')
        talk('Good Evening sir')
    

def run_jarvis():
    greeting()
    while True:
        command = take_command()
        if command == "":
            print('Please say something')
            talk('Please say something')
            # Add a pause here
            time.sleep(5)  # Wait for 5 seconds before listening again

        elif 'hello' in command or 'hi' in command or 'hey' in command or 'jarvis' in command:
            talk('hello sir, my name is jarvis, How can i help you Today')
        
        elif 'what is your name' in command or 'who are you' in command:
            talk('my name is Jarvis')

        elif 'i like u' in command or 'like u' in command or 'like you' in command or 'i like you' in command:
            talk('I like you too dear')

        elif 'who created you' in command:
            talk('I was created by my programmer')

        elif 'what you can do' in command:
            talk('I can do everthing that my programmers can program me to do, just like play music, search wikipedia, search google, open apps, close apps, etc.')

        elif 'joke' in command:
            print('Here is a joke for you')
            talk('Here is a joke for you')
            talk(pyjokes.get_joke())
        
        elif 'in youtube' in command:
            song = command.replace('play', '')
            talk('' + command)
            pywhatkit.playonyt(command)
            
        elif 'time' in command:
            current_time = datetime.datetime.now().strftime('%I:%M %p')
            print(current_time)
            talk('Current time is' + current_time)

        elif 'in wikipedia' in command:
            print('Searching wikipedia...')
            talk('Searching wikipedia...')
            pywhatkit.search(command)
        
        elif 'in google' in command:
            print('Searching google...')
            talk('Searching google...')
            pywhatkit.search(command)

        elif 'open' in command:
            command = command.replace('open', '')
            print('Opening' + command)
            talk('Opening' + command)
            pyautogui.press('super')
            pyautogui.typewrite(command)
            pyautogui.sleep(1)
            pyautogui.press('enter')
        
        elif 'close' in command:
            print('Closing the window')
            talk('Closing the window')
            pyautogui.hotkey('alt', 'f4')

        elif 'who is' in command or 'what is' in command:
            person = command.replace('who is', '')
            person = person.replace('what is', '')
            info = wikipedia.summary(person, 2)
            print(info)
            talk(info)

        elif 'remember that' in command:
            rememberMessage = command.replace('remember that', '')
            print('I will remember' + rememberMessage)
            talk('I will remember' + rememberMessage)
            remember = open('remember.txt', 'a')
            remember.write(rememberMessage)
            remember.close()
        
        elif 'what do you remember' in command:
            remember = open('remember.txt', 'r')
            print('I remember' + remember.read())
            talk('I remember' + remember.read())
            remember.close()

        elif 'clear remember file' in command:
            file = open('remember.txt', 'w')
            file.write(f'')
            print('done sir! everything is clear')
            talk('done sir! everything is clear')
            remember.close()

        elif 'shutdown' in command:
            print('Shutting down')
            talk('Shutting down')
            print('3. 2. 1')
            talk('3. 2. 1')
            os.system('shutdown /s /t 1')
        
        elif 'restart' in command:
            print('Restarting')
            talk('Restarting')
            print('3. 2. 1.')
            talk('3. 2. 1.')
            os.system('shutdown /r /t 1')

        elif 'search' in command:
            print('Searching...')
            talk('Searching...')
            usercmd = command.replace('search', '')
            usercmd = usercmd.lower()
            webbrowser.open(usercmd)
            print('Searching for' + usercmd)
            talk('Searching for' + usercmd)

        elif 'stop' in command or 'start' in command:
            pyautogui.press('k')
            print('done sir!')
            talk('done sir!')

        elif 'full screen' in command:
            pyautogui.press('f')
            print('done sir!')
            talk('done sir!')

        elif 'cinema mode' in command:
            pyautogui.press('t')
            print('done sir!')
            talk('done sir!')
            
        elif 'log off' in command:
            print('Goodbye sir!')
            talk('Goodbye sir!')
            print('I am Turning off')
            talk('I am Turning off')
            break

        elif 'close' in command:
            print('closing') 
            talk('closing')
            os.system('shutdown /s /t 1')

        else: 
            talk('I dont understand')
            print('I dont understand')

if __name__ == "__main__":
    run_jarvis()