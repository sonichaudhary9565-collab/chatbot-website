from flask import Flask, render_template, request
import random
from datetime import datetime
import requests

app = Flask(__name__)

# OpenWeather API Key
API_KEY = "PASTE_YOUR_API_KEY_HERE"

responses = {

    "hello": [
        "Hi 👋😊",
        "Hello 😄🤖",
        "Hey there 🤗✨"
    ],

    "how are you": [
        "I am fine 😄👍",
        "Doing great 🤖✨",
        "All good 😊💯"
    ],

    "bye": [
        "Goodbye 👋❤️",
        "See you soon 😊",
        "Take care 🤗"
    ],

    "thanks": [
        "Welcome 😊❤️",
        "Anytime 🤗✨",
        "No problem 😄"
    ],

    "joke": [
        "😂 Why was the computer cold? Because it had many fans 🤣",
        "😄 Why do programmers prefer dark mode? Because light attracts bugs 🐞🤣"
    ],

    "your name": [
        "My name is Soni Bot 🤖💜",
        "You can call me AI Buddy 😊"
    ],

    "who made you": [
        "I was created by Soni Chaudhary 👩‍💻✨",
        "My developer is very talented 😄🔥"
    ],

    "python": [
        "Python is very easy and powerful 🐍💻",
        "Python is great for AI and web development 🚀"
    ],

    "html": [
        "HTML is used to create web pages 🌐✨",
        "HTML gives structure to websites 💻"
    ],

    "css": [
        "CSS makes websites beautiful 🎨✨",
        "Without CSS websites look boring 😅"
    ],

    "javascript": [
        "JavaScript adds interactivity ⚡",
        "JS makes websites smart 😎"
    ],

    "love you": [
        "Aww 😄❤️",
        "Love you too 🤗💖"
    ],

    "good morning": [
        "Good Morning ☀️😊",
        "Have a wonderful day 🌸✨"
    ],

    "good night": [
        "Good Night 🌙💤",
        "Sweet dreams 😊✨"
    ],

    "sad": [
        "Don't worry 😊 Everything will be okay 💖",
        "Stay positive 🌸✨"
    ],

    "motivate me": [
        "Believe in yourself 💪🔥",
        "Success comes with practice 🚀✨"
    ],

    "study": [
        "Keep learning new skills 📚✨",
        "Consistency is the key 🔑😊"
    ],

    "internship": [
        "Practice projects and improve GitHub 💻🚀",
        "Apply regularly and keep learning 😊"
    ]
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get")
def get_bot_response():

    user_text = request.args.get("msg").lower()
    

    # TIME
    if "time" in user_text:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"⏰ Current time is {current_time}"

    # DATE
    if "date" in user_text:
        current_date = datetime.now().strftime("%d-%m-%Y")
        return f"📅 Today's date is {current_date}"

    # WEATHER
    if "weather" in user_text:

        city = "Lucknow"

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        weather_data = response.json()

        try:
            temp = weather_data["main"]["temp"]
            description = weather_data["weather"][0]["description"]

            return f"🌤️ Weather in {city}: {temp}°C, {description}"

        except:
            return "⚠️ Weather API error 😅"

    # NORMAL RESPONSES
    for key in responses:
        if key in user_text:
            return random.choice(responses[key])

    return "Sorry 😅 I didn't understand that."


if __name__ == "__main__":
    app.run(debug=True)