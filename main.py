import tkinter as tk
from tkinter import messagebox
import random
import time

# Try importing winsound (Windows only)
try:
    import winsound
    alarm_available = True
except:
    alarm_available = False

# Password settings
PASSWORD = "devi2407"
attempts = 0
MAX_ATTEMPTS = 2

# Simulated locations
locations = [
    ("Chennai", "13.0827", "80.2707"),
    ("Mumbai", "19.0760", "72.8777"),
    ("Delhi", "28.7041", "77.1025"),
    ("Bangalore", "12.9716", "77.5946")
]

# Function to get random location
def show_location():
    city, lat, lon = random.choice(locations)
    return f"City: {city}\nLatitude: {lat}\nLongitude: {lon}"

# Alarm function (10 times)
def play_alarm():
    if alarm_available:
        for i in range(10):  # 🔁 repeat 10 times
            winsound.Beep(1000, 500)
            time.sleep(0.2)
    else:
        for i in range(10):
            print("🔊 ALARM!")
            time.sleep(0.2)

# Password check function
def check_password():
    global attempts
    user = entry.get()

    if user == PASSWORD:
        messagebox.showinfo("Success", "Phone Unlocked Successfully ✅")
        attempts = 0
        entry.delete(0, tk.END)
    else:
        attempts += 1
        messagebox.showwarning("Error", f"Wrong Password! Attempt {attempts}")
        entry.delete(0, tk.END)

        if attempts >= MAX_ATTEMPTS:
            play_alarm()  # 🔊 Alarm
            location_info = show_location()  # 📍 Location
            messagebox.showerror(
                "🚨 ALERT",
                f"Intruder Detected!\n\n{location_info}"
            )

# GUI setup
root = tk.Tk()
root.title("Mobile Theft Detection System")
root.geometry("350x220")

tk.Label(root, text="Enter Password", font=("Arial", 14)).pack(pady=10)

entry = tk.Entry(root, show="*", font=("Arial", 14))
entry.pack(pady=5)

tk.Button(root, text="Unlock", command=check_password, font=("Arial", 12)).pack(pady=10)

root.mainloop()