import tkinter as tk

# Function to perform arithmetic operations
def on_click(button_text):
    current = entry.get()
    
    # If '=' is pressed, evaluate the expression
    if button_text == "=":
        try:
            result = str(eval(current))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception as e:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif button_text == "C":
        entry.delete(0, tk.END)  # Clear the entry field
    else:
        entry.insert(tk.END, button_text)  # Add number or operator to the current entry

# Set up the main window
root = tk.Tk()
root.title("Basic Calculator")
root.geometry("400x600")
root.config(bg="black")  # Set the background color to black

# Entry widget to display the current expression or result
entry = tk.Entry(root, font=("Arial", 24), width=15, borderwidth=2, relief="solid", bg="white", fg="black", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

# Button layout (numbers + operators)
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
    ('C', 5, 0)  # Clear button
]

# Create buttons for numbers and operators
for (text, row, col) in buttons:
    button = tk.Button(root, text=text, font=("Arial", 18), width=5, height=2, bg="white", fg="black", borderwidth=2, relief="solid",
                       activebackground="lightgray", activeforeground="blue", command=lambda t=text: on_click(t))
    
    # Special styling for arithmetic operators
    if text in ('+', '-', '*', '/'):
        button.config(fg="blue")
    
    button.grid(row=row, column=col, padx=5, pady=5)

# Run the application
root.mainloop()
