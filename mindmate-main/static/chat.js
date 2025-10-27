// 🌟 Chat History stored in localStorage
let chatHistory = JSON.parse(localStorage.getItem('chatHistory')) || [];
const chatBox = document.getElementById("chat-box");

// Render previous messages
chatHistory.forEach(msg => renderMessage(msg.role, msg.message));

// ✅ Prompt-Response Mapping
const prompts = {
    // Greetings
    "hi": "Hi there! How are you feeling today?",
    "hello": "Hello! I’m here for you.",
    "hey": "Hey! How’s your day going?",
    "good morning": "Good morning! Hope you have a wonderful day.",
    "good evening": "Good evening! How are you feeling tonight?",

    // Mood / Feelings
    "i feel sad": "I’m sorry you feel that way. Want to talk about it?",
    "i feel happy": "That’s great! What made you happy?",
    "i feel anxious": "Take a moment to breathe… You’re safe.",
    "i feel lonely": "Remember, you’re not alone. I’m here to chat.",
    "i feel tired": "Make sure to rest! Your well-being is important.",

    // Motivation
    "i feel unmotivated": "Every small step counts! What’s one tiny goal you can do today?",
    "i failed": "Failure is part of learning. Keep moving forward!",
    "i need motivation": "You are capable and strong. Keep believing in yourself.",

    // Self-care
    "i can’t sleep": "Try reading a book, listening to calm music, or meditating.",
    "i’m stressed": "Focus on one thing at a time. A short walk can help.",
    "i’m bored": "Try a new hobby, doodling, or listening to music.",
    "i’m angry": "Take deep breaths or write down your thoughts safely.",

    // Mindfulness / Reflection
    "i want to meditate": "Find a quiet spot, close your eyes, and focus on your breath.",
    "i want to journal": "Write down your thoughts, feelings, or what you’re grateful for.",
    "i want to relax": "Try stretching, listening to music, or deep breathing exercises.",

    // Fun
    "tell me a joke": "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "tell me something interesting": "Did you know? Listening to music can improve your mood and reduce stress.",
    "let’s chat": "Sure! What’s on your mind today?",
};

// 🌱 Render a message in the chat
function renderMessage(role, message) {
    const div = document.createElement("div");
    div.classList.add("message", role);
    div.textContent = message;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// 🌟 Send user message
function sendMessage() {
    const userInput = document.getElementById("user-input").value.trim();
    if (!userInput) return;

    addMessage("user", userInput);
    document.getElementById("user-input").value = "";

    // Get offline response
    const response = getResponse(userInput);
    addMessage("ai", response);
}

// 🌈 Mood buttons
function sendMood(mood) {
    addMessage("user", `My mood is: ${mood}`);
    const response = getResponse(`I feel ${mood.toLowerCase()}`);
    addMessage("ai", response);
}

// 🌟 Add message to chat and store in localStorage
function addMessage(role, message) {
    renderMessage(role, message);
    chatHistory.push({role, message});
    localStorage.setItem('chatHistory', JSON.stringify(chatHistory));
}

// 🌟 Get response based on predefined prompts
function getResponse(userMessage) {
    const msg = userMessage.toLowerCase();
    for (let key in prompts) {
        if (msg.includes(key)) {
            return prompts[key];
        }
    }
    return "I’m here to listen. Can you tell me more?";
}

// Optional: Clear chat history
function clearChat() {
    chatHistory = [];
    localStorage.removeItem('chatHistory');
    chatBox.innerHTML = "";
}
async function loadDailyChallenge() {
    try {
        const response = await fetch('/daily-challenge');
        const data = await response.json();
        document.getElementById('daily-challenge').textContent = data.challenge;
    } catch {
        document.getElementById('daily-challenge').textContent = "Stay positive and take care today! 🌸";
    }
}

// Load challenge on page load
window.onload = loadDailyChallenge;
