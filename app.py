from flask import Flask, render_template, request, jsonify, session
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'mindmate_secret_key'

# Ensure data directory exists
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Routes
@app.route('/')
def splash():
    return render_template('splash.html')

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/journal')
def journal():
    return render_template('journal.html')

@app.route('/mood')
def mood():
    return render_template('mood.html')

@app.route('/stats')
def stats():
    return render_template('stats.html')

@app.route('/save_journal', methods=['POST'])
def save_journal():
    data = request.json
    entry = {
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'content': data.get('content', ''),
        'mood': data.get('mood', 'neutral')
    }
    
    journal_file = os.path.join(DATA_DIR, 'journal.json')
    
    # Load existing entries or create new list
    if os.path.exists(journal_file):
        with open(journal_file, 'r') as f:
            try:
                entries = json.load(f)
            except json.JSONDecodeError:
                entries = []
    else:
        entries = []
    
    # Add new entry and save
    entries.append(entry)
    with open(journal_file, 'w') as f:
        json.dump(entries, f, indent=2)
    
    return jsonify({'status': 'success'})

@app.route('/get_journal_entries', methods=['GET'])
def get_journal_entries():
    journal_file = os.path.join(DATA_DIR, 'journal.json')
    
    if os.path.exists(journal_file):
        with open(journal_file, 'r') as f:
            try:
                entries = json.load(f)
            except json.JSONDecodeError:
                entries = []
    else:
        entries = []
    
    return jsonify(entries)

@app.route('/save_mood', methods=['POST'])
def save_mood():
    data = request.json
    mood_entry = {
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'mood': data.get('mood', 'neutral'),
        'notes': data.get('notes', '')
    }
    
    mood_file = os.path.join(DATA_DIR, 'moods.json')
    
    # Load existing entries or create new list
    if os.path.exists(mood_file):
        with open(mood_file, 'r') as f:
            try:
                moods = json.load(f)
            except json.JSONDecodeError:
                moods = []
    else:
        moods = []
    
    # Add new entry and save
    moods.append(mood_entry)
    with open(mood_file, 'w') as f:
        json.dump(moods, f, indent=2)
    
    return jsonify({'status': 'success'})

@app.route('/get_moods', methods=['GET'])
def get_moods():
    mood_file = os.path.join(DATA_DIR, 'moods.json')
    
    if os.path.exists(mood_file):
        with open(mood_file, 'r') as f:
            try:
                moods = json.load(f)
            except json.JSONDecodeError:
                moods = []
    else:
        moods = []
    
    return jsonify(moods)

if __name__ == '__main__':
    app.run(debug=True)