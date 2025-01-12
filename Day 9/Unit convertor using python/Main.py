import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # Import Pillow modules

# Conversion Functions (same as before)
def convert_temperature(value, from_unit, to_unit):
    if from_unit == "Celsius":
        if to_unit == "Fahrenheit":
            return (value * 9/5) + 32
        elif to_unit == "Kelvin":
            return value + 273.15
        else:
            return value
    elif from_unit == "Fahrenheit":
        if to_unit == "Celsius":
            return (value - 32) * 5/9
        elif to_unit == "Kelvin":
            return ((value - 32) * 5/9) + 273.15
        else:
            return value
    elif from_unit == "Kelvin":
        if to_unit == "Celsius":
            return value - 273.15
        elif to_unit == "Fahrenheit":
            return ((value - 273.15) * 9/5) + 32
        else:
            return value

def convert_weight(value, from_unit, to_unit):
    if from_unit == "Kilograms":
        if to_unit == "Pounds":
            return value * 2.20462
        elif to_unit == "Grams":
            return value * 1000
        else:
            return value
    elif from_unit == "Pounds":
        if to_unit == "Kilograms":
            return value * 0.453592
        elif to_unit == "Grams":
            return value * 453.592
        else:
            return value
    elif from_unit == "Grams":
        if to_unit == "Kilograms":
            return value / 1000
        elif to_unit == "Pounds":
            return value / 453.592
        else:
            return value

def convert_distance(value, from_unit, to_unit):
    if from_unit == "Kilometers":
        if to_unit == "Miles":
            return value * 0.621371
        elif to_unit == "Meters":
            return value * 1000
        else:
            return value
    elif from_unit == "Miles":
        if to_unit == "Kilometers":
            return value * 1.60934
        elif to_unit == "Meters":
            return value * 1609.34
        else:
            return value
    elif from_unit == "Meters":
        if to_unit == "Kilometers":
            return value / 1000
        elif to_unit == "Miles":
            return value / 1609.34
        else:
            return value

# Convert function
def convert():
    try:
        value = float(entry_value.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number.")
        return
    
    from_unit = combo_from.get()
    to_unit = combo_to.get()
    category = combo_category.get()

    if category == "Temperature":
        result = convert_temperature(value, from_unit, to_unit)
    elif category == "Weight":
        result = convert_weight(value, from_unit, to_unit)
    elif category == "Distance":
        result = convert_distance(value, from_unit, to_unit)
    
    label_result.config(text=f"Converted Value: {result:.2f}")

# Main Application Window
root = tk.Tk()
root.title("Unit Converter")
root.geometry("500x400")

# Using PIL to load the background image
image_path = r"C:\Users\Sachin\OneDrive\Desktop\Githubprojectsssssss\Day 9\Unit convertor using python\Backgroundimg.png"
try:
    # Open image with PIL
    image = Image.open(image_path)
    background_image = ImageTk.PhotoImage(image)  # Convert to a format Tkinter can use
except Exception as e:
    messagebox.showerror("Error", f"Unable to load image: {str(e)}")
    background_image = None

# If image is loaded successfully, set it as the background
if background_image:
    background_label = tk.Label(root, image=background_image)
    background_label.place(relwidth=1, relheight=1)  # Make the background image cover the entire window

# Frame for the content
frame = tk.Frame(root, bg="#f4f4f9", bd=10)
frame.place(relwidth=1, relheight=1)

# Category Dropdown
combo_category = tk.StringVar()
combo_category.set("Temperature")  # Default Category
label_category = tk.Label(frame, text="Select Category", font=("Arial", 14, "bold"), fg="#2a4d56", bg="#f4f4f9")
label_category.pack(pady=10)

category_options = ["Temperature", "Weight", "Distance"]
category_menu = tk.OptionMenu(frame, combo_category, *category_options)
category_menu.config(font=("Arial", 12), width=20)
category_menu.pack(pady=10)

# Value Input
label_value = tk.Label(frame, text="Enter Value:", font=("Arial", 12, "bold"), fg="#2a4d56", bg="#f4f4f9")
label_value.pack(pady=5)
entry_value = tk.Entry(frame, font=("Arial", 12), width=25, bg="#e0f7fa", bd=2)
entry_value.pack(pady=5)

# From Unit Dropdown
label_from = tk.Label(frame, text="From Unit:", font=("Arial", 12, "bold"), fg="#2a4d56", bg="#f4f4f9")
label_from.pack(pady=5)

combo_from = tk.StringVar()
combo_from.set("Celsius")  # Default unit
from_units = ["Celsius", "Fahrenheit", "Kelvin", "Kilograms", "Pounds", "Grams", "Kilometers", "Miles", "Meters"]
from_menu = tk.OptionMenu(frame, combo_from, *from_units)
from_menu.config(font=("Arial", 12), width=20)
from_menu.pack(pady=5)

# To Unit Dropdown
label_to = tk.Label(frame, text="To Unit:", font=("Arial", 12, "bold"), fg="#2a4d56", bg="#f4f4f9")
label_to.pack(pady=5)

combo_to = tk.StringVar()
combo_to.set("Fahrenheit")  # Default unit
to_menu = tk.OptionMenu(frame, combo_to, *from_units)
to_menu.config(font=("Arial", 12), width=20)
to_menu.pack(pady=5)

# Convert Button
convert_button = tk.Button(frame, text="Convert", font=("Arial", 14, "bold"), fg="white", bg="#00796b", command=convert)
convert_button.pack(pady=20)

# Result Label
label_result = tk.Label(frame, text="Converted Value:", font=("Arial", 14, "bold"), fg="#00796b", bg="#f4f4f9")
label_result.pack(pady=10)

# Start the application
root.mainloop()
