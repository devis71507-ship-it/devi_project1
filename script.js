let PASSWORD = "1234";
let attempts = 0;
let MAX_ATTEMPTS = 3;

let locations = ["Chennai", "Mumbai", "Delhi", "Bangalore"];

// 📍 Random Location
function getLocation() {
    return locations[Math.floor(Math.random() * locations.length)];
}

// 🔊 Beep Sound (10 times)
function playAlarm() {
    for (let i = 0; i < 10; i++) {
        setTimeout(() => {
            let audio = new Audio("https://www.soundjay.com/button/beep-07.wav");
            audio.play();
        }, i * 600); // gap between beeps
    }
}

// 🔐 Password Check
function checkPassword() {
    let input = document.getElementById("password").value;
    let message = document.getElementById("message");

    if (input === PASSWORD) {
        message.innerHTML = "✅ Unlocked Successfully";
        message.style.color = "lightgreen";
        attempts = 0;
    } else {
        attempts++;
        message.innerHTML = "❌ Wrong Password! Attempt " + attempts;
        message.style.color = "red";

        if (attempts >= MAX_ATTEMPTS) {
            playAlarm(); // 🔊 Alarm
            alert("🚨 Intruder Detected!\nLocation: " + getLocation());
        }
    }
}