function saveMood() {
    const mood = document.getElementById("mood").value;
    const intensity = document.getElementById("intensity").value;
    const moodList = document.getElementById("mood-list");

    // Save to localStorage
    let moods = JSON.parse(localStorage.getItem("moods") || "[]");
    moods.push({ mood, intensity, date: new Date().toLocaleDateString() });
    localStorage.setItem("moods", JSON.stringify(moods));

    renderMoods();
}

function renderMoods() {
    const moodList = document.getElementById("mood-list");
    let moods = JSON.parse(localStorage.getItem("moods") || "[]");
    moodList.innerHTML = "";
    moods.forEach(m => {
        const li = document.createElement("li");
        li.textContent = `${m.date}: ${m.mood} (Intensity: ${m.intensity})`;
        moodList.appendChild(li);
    });
}

window.onload = renderMoods;
