import os
import json
import re
import bcrypt
import pyotp
import secrets
import string
from cryptography.fernet import Fernet
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
from PIL import Image, ImageTk  # Import Pillow for image handling

# Utility functions (Key management, Encryption/Decryption)
def generate_key():
    return Fernet.generate_key()

def load_key():
    if os.path.exists("secret.key"):
        with open("secret.key", "rb") as key_file:
            return key_file.read()
    else:
        key = generate_key()
        with open("secret.key", "wb") as key_file:
            key_file.write(key)
        return key

def encrypt_password(password, key):
    f = Fernet(key)
    encrypted_password = f.encrypt(password.encode())
    return encrypted_password

def decrypt_password(encrypted_password, key):
    f = Fernet(key)
    decrypted_password = f.decrypt(encrypted_password).decode()
    return decrypted_password

# Password Strength Checker
def check_password_strength(password):
    if len(password) < 8:
        return False
    if not re.search("[a-z]", password):
        return False
    if not re.search("[A-Z]", password):
        return False
    if not re.search("[0-9]", password):
        return False
    if not re.search("[@#$%^&+=]", password):
        return False
    return True

# Password Expiry
def store_password_with_expiry(service, password, key):
    encrypted_password = encrypt_password(password, key)
    last_updated = datetime.now().isoformat()

    data = load_data()
    data[service] = {"password": encrypted_password.decode(), "last_updated": last_updated}

    with open("passwords.json", "w") as file:
        json.dump(data, file, indent=4)

    return "Password for {} has been stored.".format(service)

def load_data():
    if os.path.exists("passwords.json"):
        with open("passwords.json", "r") as file:
            return json.load(file)
    else:
        return {}

def check_password_expiry(service):
    data = load_data()

    if service in data:
        last_updated = datetime.fromisoformat(data[service]["last_updated"])
        expiry_date = last_updated + timedelta(days=90)

        if datetime.now() > expiry_date:
            return f"Password for {service} is expired. Consider changing it."
        else:
            return f"Password for {service} is still valid."
    else:
        return f"No data found for {service}."

# Master Password Hashing
def hash_master_password(master_password):
    return bcrypt.hashpw(master_password.encode(), bcrypt.gensalt())

def check_master_password(stored_hash, entered_password):
    return bcrypt.checkpw(entered_password.encode(), stored_hash)

# Password Generation
def generate_random_password(length=16):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for i in range(length))

# Two-Factor Authentication (2FA)
def generate_2fa_code():
    totp = pyotp.TOTP(pyotp.random_base32())
    return totp.now()

def verify_2fa_code(secret, code):
    totp = pyotp.TOTP(secret)
    return totp.verify(code)

# Secure Backup
def backup_passwords(key):
    data = load_data()
    encrypted_data = encrypt_password(json.dumps(data), key)

    with open("password_backup.json", "wb") as backup_file:
        backup_file.write(encrypted_data)

def restore_passwords(key):
    with open("password_backup.json", "rb") as backup_file:
        encrypted_data = backup_file.read()

    decrypted_data = decrypt_password(encrypted_data, key)
    restored_data = json.loads(decrypted_data)

    with open("passwords.json", "w") as file:
        json.dump(restored_data, file, indent=4)

# Main GUI class
class PasswordManagerApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Trendy Password Manager")
        self.master.geometry("600x600")
        self.master.config(bg="#f0f0f0")

        # Set up background image (ensure you have an image file named "background.jpg" in the same folder)
        bg_image_path = r"C:\Users\Sachin\OneDrive\Desktop\Githubprojectsssssss\Day 7\password manager using python\background_img.png"  # Use raw string for path

        # Use Pillow to load the image
        self.bg_image = Image.open(bg_image_path)
        self.bg_image = self.bg_image.resize((600, 600))  # Resize to fit the window
        self.bg_image = ImageTk.PhotoImage(self.bg_image)  # Convert to Tkinter-compatible format

        # Create a label to display the background image
        self.bg_label = tk.Label(self.master, image=self.bg_image)
        self.bg_label.place(relwidth=1, relheight=1)  # Set the image to cover the whole window

        self.key = load_key()
        self.master_password_hash = None

        # Start with Login Frame
        self.login_frame = tk.Frame(self.master, bg="#f0f0f0")
        self.login_frame.pack(fill="both", expand=True)
        
        self.create_login_widgets()

    def create_login_widgets(self):
        title_label = tk.Label(self.login_frame, text="Welcome to Trendy Password Manager", font=("Arial", 20, "bold"), fg="black", bg="#f0f0f0")
        title_label.pack(pady=20)

        self.master_password_button = tk.Button(self.login_frame, text="Set Master Password", command=self.set_master_password, width=30, height=2, font=("Arial", 10, "bold"), bg="#A8D0FF")
        self.master_password_button.pack(pady=10)

    def set_master_password(self):
        master_password = simpledialog.askstring("Master Password", "Set a Master Password", show="*")
        if master_password:
            self.master_password_hash = hash_master_password(master_password)
            messagebox.showinfo("Success", "Master password set successfully!")
            self.show_main_window()
        else:
            self.handle_wrong_credentials()

    def handle_wrong_credentials(self):
        # Set the window background to red and show the wrong credentials message
        self.master.config(bg="red")
        error_label = tk.Label(self.master, text="Wrong credentials! Try again.", font=("Arial", 14), fg="white", bg="red")
        error_label.place(relx=0.5, rely=0.4, anchor="center")
        self.master.after(2000, lambda: self.master.config(bg="#f0f0f0"))  # Reset background color after 2 seconds

    def show_main_window(self):
        # Remove login frame
        self.login_frame.pack_forget()

        # Create the main interface
        self.main_frame = tk.Frame(self.master, bg="#f0f0f0")
        self.main_frame.pack(fill="both", expand=True)

        # Heading
        self.heading = tk.Label(self.main_frame, text="Trendy Password Manager", font=("Arial", 20, "bold"), fg="black", bg="#f0f0f0")
        self.heading.pack(pady=20)

        # Store Password
        self.store_button = tk.Button(self.main_frame, text="Store Password", command=self.store_password, width=30, height=2, font=("Arial", 10, "bold"), bg="#A8D0FF")
        self.store_button.pack(pady=10)

        # Retrieve Password
        self.retrieve_button = tk.Button(self.main_frame, text="Retrieve Password", command=self.retrieve_password, width=30, height=2, font=("Arial", 10, "bold"), bg="#A8D0FF")
        self.retrieve_button.pack(pady=10)

        # Backup and Restore
        self.backup_button = tk.Button(self.main_frame, text="Backup Passwords", command=self.backup_passwords, width=30, height=2, font=("Arial", 10, "bold"), bg="#A8D0FF")
        self.backup_button.pack(pady=10)

        self.restore_button = tk.Button(self.main_frame, text="Restore Passwords", command=self.restore_passwords, width=30, height=2, font=("Arial", 10, "bold"), bg="#A8D0FF")
        self.restore_button.pack(pady=10)

        # Password Generation
        self.gen_pass_button = tk.Button(self.main_frame, text="Generate Random Password", command=self.generate_password, width=30, height=2, font=("Arial", 10, "bold"), bg="#A8D0FF")
        self.gen_pass_button.pack(pady=10)

        # Logout Button
        self.logout_button = tk.Button(self.main_frame, text="Logout", command=self.logout, width=30, height=2, font=("Arial", 10, "bold"), bg="#A8D0FF")
        self.logout_button.pack(pady=10)

    def store_password(self):
        service = simpledialog.askstring("Service", "Enter the service name:")
        password = simpledialog.askstring("Password", "Enter the password:", show="*")

        if not check_password_strength(password):
            messagebox.showerror("Weak Password", "Password must be at least 8 characters long, and include uppercase, lowercase, numbers, and symbols.")
            return

        message = store_password_with_expiry(service, password, self.key)
        messagebox.showinfo("Success", message)

    def retrieve_password(self):
        service = simpledialog.askstring("Service", "Enter the service name:")
        data = load_data()

        if service in data:
            encrypted_password = data[service]["password"].encode()
            decrypted_password = decrypt_password(encrypted_password, self.key)
            messagebox.showinfo("Password", f"Password for {service}: {decrypted_password}")
        else:
            messagebox.showerror("Error", f"No password found for {service}.")

    def backup_passwords(self):
        backup_passwords(self.key)
        messagebox.showinfo("Success", "Passwords backed up successfully!")

    def restore_passwords(self):
        restore_passwords(self.key)
        messagebox.showinfo("Success", "Passwords restored successfully!")

    def generate_password(self):
        length = simpledialog.askinteger("Password Length", "Enter length of password:", minvalue=8, maxvalue=32)
        if length:
            password = generate_random_password(length)
            messagebox.showinfo("Generated Password", f"Your generated password: {password}")

    def logout(self):
        self.master_password_hash = None
        self.main_frame.pack_forget()
        self.create_login_widgets()


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordManagerApp(root)
    root.mainloop()
