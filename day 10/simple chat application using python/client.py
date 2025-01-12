import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

# Function to handle receiving messages from the server
def receive_messages(client_socket, text_area):
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if message:
                text_area.insert(tk.END, message + '\n')
                text_area.yview(tk.END)
        except:
            break

# Function to handle sending messages to the server
def send_message(client_socket, entry_field):
    message = entry_field.get()
    if message:
        client_socket.send(message.encode())
        entry_field.delete(0, tk.END)

# Create the main window (GUI)
def start_gui(client_socket):
    # Set up the main window
    window = tk.Tk()
    window.title("Chat Client")

    # Create a ScrolledText widget to display messages
    text_area = scrolledtext.ScrolledText(window, width=50, height=20)
    text_area.pack(pady=10)
    text_area.config(state=tk.DISABLED)  # Make the text area read-only initially

    # Create an entry field for typing messages
    entry_field = tk.Entry(window, width=40)
    entry_field.pack(pady=10)

    # Create a send button
    send_button = tk.Button(window, text="Send", width=10, command=lambda: send_message(client_socket, entry_field))
    send_button.pack(pady=10)

    # Start a thread to receive messages from the server
    threading.Thread(target=receive_messages, args=(client_socket, text_area), daemon=True).start()

    # Run the GUI loop
    window.mainloop()

# Client setup
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 12345))  # Connect to the server

    # Ask for the username
    username = input("Enter your username: ")
    client_socket.send(username.encode())

    # Start the GUI
    start_gui(client_socket)

# Run the client
if __name__ == "__main__":
    start_client()
