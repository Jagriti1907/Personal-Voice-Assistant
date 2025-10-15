
import pyttsx3
import speech_recognition as sr
import requests

# Initialize the Text-to-Speech Engine
try:
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
except Exception as e:
    print(f"Error initializing text-to-speech engine: {e}")
    print("Please ensure you have a SAPI5 compatible TTS engine installed.")
    exit()

# --- Core Functions ---

def speak(audio_string):
    """This function takes a text string and speaks it out loud."""
    print(f"Assistant: {audio_string}")
    engine.say(audio_string)
    engine.runAndWait()

def take_command():
    """Listens for voice commands via the microphone and returns them as text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.pause_threshold = 1
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return "none"
    except sr.RequestError:
        speak("Sorry, my speech service is down. Please check your internet connection.")
        return "none"
    except Exception as e:
        print(f"An error occurred: {e}")
        return "none"

# --- Feature Functions ---

def get_weather(city_name):
    """Fetches and speaks the current weather for a specified city."""
    # Your OpenWeatherMap API Key has been added here
    api_key = "66be01aa89ff23f82de9ebac1593c9b5"
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}appid={api_key}&q={city_name}&units=metric"
    
    try:
        response = requests.get(complete_url)
        data = response.json()

        if data.get("cod") != "404":
            main_data = data.get("main", {})
            temperature = main_data.get("temp")
            weather_description = data.get("weather", [{}])[0].get("description")
            speak(f"The temperature in {city_name} is {temperature} degrees Celsius with {weather_description}.")
        else:
            speak(f"Sorry, I couldn't find the weather for {city_name}.")
    except requests.ConnectionError:
        speak("I couldn't connect to the weather service. Please check your internet connection.")
    except Exception as e:
        speak("An error occurred while fetching the weather.")
        print(e)

def get_news():
    """Fetches and reads top headlines using the NewsData.io API."""
    # Your NewsData.io API Key has been added here
    api_key = "pub_8a56de90bda5497dac2232240e12ebf4"
    
    base_url = "https://newsdata.io/api/1/news"
    complete_url = f"{base_url}?apikey={api_key}&country=in&language=en"

    try:
        response = requests.get(complete_url)
        data = response.json()
        
        if data.get("status") == "success":
            articles = data.get("results", [])
            if not articles:
                speak("Sorry, I couldn't find any news headlines right now.")
                return

            speak("Here are the top 3 news headlines:")
            for i, article in enumerate(articles[:3]):
                speak(f"Headline {i+1}: {article['title']}")
        else:
            speak("Sorry, I couldn't retrieve the news. The API may have returned an error.")
            print(f"API Error details: {data}")
            
    except Exception as e:
        speak("Sorry, I am unable to fetch the news at the moment.")
        print(f"Error fetching news: {e}")
        def set_reminder(): """A simple function to set a reminder."""
    speak("What should I remind you about?")
    reminder_text = take_command()
    if reminder_text != "none":
        speak(f"Okay, I will remember that: {reminder_text}")
    else:
        speak("I didn't hear a reminder. Please try again.")

# --- Main Execution Loop ---

if __name__ == "__main__":
    speak("Hello, I am your personal assistant. How can I help you today?")
    
    while True:
        command = take_command()

        if "weather" in command:
            speak("Which city's weather would you like to know?")
            city = take_command()
            if city != "none":
                get_weather(city)

        elif "news" in command:
            get_news()
            
        elif "remind me" in command or "reminder" in command:
            set_reminder()

        elif "stop" in command or "exit" in command or "quit" in command:
            speak("Goodbye! Have a great day.")
            break
            
        elif command == "none":
            continue
            
        else:
            speak("I can't perform that action yet. Please try another command.")