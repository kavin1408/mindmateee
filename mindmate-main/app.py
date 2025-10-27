from flask import Flask, render_template, request, jsonify, redirect, url_for
import openai
import os
from datetime import datetime
import random



app = Flask(__name__)

# 🔑 OpenAI API key (set as environment variable)
openai.api_key = os.getenv("OPENAI_API_KEY")

# In-memory storage for moods (demo; replace with DB for production)
mood_log = []

# ------------------ ROUTES ------------------

# Splash page
@app.route('/')
def splash():
    return render_template('splash.html')

# Home chat page
@app.route('/home')
def home():
    return render_template('index.html')

# Mood tracker page
@app.route('/mood')
def mood_page():
    return render_template('mood.html', mood_log=mood_log)

# Chat API endpoint
@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message")
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are MindMate, a friendly AI mental health companion."},
                {"role": "user", "content": user_message}
            ]
        )
        reply = response['choices'][0]['message']['content']
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"Sorry, AI is unavailable. ({e})"})

# Log mood endpoint (POST)
@app.route('/log-mood', methods=['POST'])
def log_mood():
    data = request.json
    mood_entry = {
        "mood": data.get("mood"),
        "sleep": data.get("sleep"),
        "diet": data.get("diet"),
        "social": data.get("social"),
        "screen": data.get("screen"),
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    mood_log.append(mood_entry)
    return jsonify({"status": "success", **mood_entry})

# Return mood logs as JSON
@app.route('/mood-data')
def get_mood_data():
    return jsonify(mood_log)

# Stats page (optional for advanced dashboard)
@app.route('/stats')
def stats():
    return render_template('stats.html')

# Redirect unknown routes to home
@app.errorhandler(404)
def page_not_found(e):
    return redirect(url_for('home'))

# List of daily self-care challenges
daily_challenges = [
    "🌞 Today’s focus: drink 8 glasses of water and take 5 deep breaths when stressed.",
    "📝 Today’s focus: write down 3 things you are grateful for.",
    "🚶 Today’s focus: take a 15-minute walk outside.",
    "📵 Today’s focus: take a 1-hour break from screens.",
    "🎶 Today’s focus: listen to your favorite song and relax.",
    "💤 Today’s focus: sleep at least 7 hours tonight.",
    "🧘 Today’s focus: do a 5-minute meditation or stretch."
]

@app.route('/daily-challenge')
def daily_challenge():
    challenge = random.choice(daily_challenges)
    return jsonify({"challenge": challenge})



if __name__ == "__main__":
    app.run(debug=True)
