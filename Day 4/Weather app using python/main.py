import tkinter as tk
from tkinter import messagebox
import requests

# OpenWeatherMap API key
api_key = "e6b5b448497ebfa72d188575b3ba3f85" 

# Function to get weather data
def get_weather():
    city = city_entry.get()  # Get the city from the entry widget

    if city == "":
        messagebox.showerror("Input Error", "Please enter a city name.")
        return

    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(complete_url)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("City Not Found", f"City {city} not found!")
        else:
            main = data["main"]
            weather = data["weather"][0]
            wind = data["wind"]
            city_name = data["name"]

            # Display the weather data in the labels
            result_label.config(text=f"Weather in {city_name}:\n"
                                    f"Temperature: {main['temp']}°C\n"
                                    f"Weather: {weather['description']}\n"
                                    f"Wind Speed: {wind['speed']} m/s")
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", f"Error fetching data: {e}")

# Set up the main window
root = tk.Tk()
root.title("Weather App")
root.geometry("400x300")  # Set initial window size
root.resizable(True, True)  # Allow resizing

# Set background color for the main window
root.config(bg="#f0f8ff")

# Create a label, entry, and button with styling
city_label = tk.Label(root, text="Enter City:", font=("Helvetica", 14), bg="#f0f8ff")
city_label.grid(row=0, column=0, pady=10, padx=20, sticky="w")

city_entry = tk.Entry(root, font=("Helvetica", 14), width=20)
city_entry.grid(row=0, column=1, pady=10, padx=20)

search_button = tk.Button(root, text="Get Weather", command=get_weather, 
                           font=("Helvetica", 14), bg="#4CAF50", fg="white", relief="raised", bd=2)
search_button.grid(row=1, column=0, columnspan=2, pady=10)

# Create a label to display the weather results
result_label = tk.Label(root, text="", font=("Helvetica", 12), bg="#f0f8ff", justify="left")
result_label.grid(row=2, column=0, columnspan=2, pady=10, padx=20)

# Run the app
root.mainloop()
