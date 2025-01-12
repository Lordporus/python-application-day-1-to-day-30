import json
import os
import tkinter as tk
from tkinter import messagebox

# File to store leads
LEADS_FILE = "leads.json"

# Initialize the leads file if not present
if not os.path.exists(LEADS_FILE):
    with open(LEADS_FILE, 'w') as file:
        json.dump([], file)  # Start with an empty list of leads

# Function to add a lead
def add_lead():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    if name and email and phone:
        lead = {"name": name, "email": email, "phone": phone}

        with open(LEADS_FILE, 'r') as file:
            leads = json.load(file)

        leads.append(lead)

        with open(LEADS_FILE, 'w') as file:
            json.dump(leads, file, indent=4)

        messagebox.showinfo("Success", "Lead added successfully!")
        clear_fields()
    else:
        messagebox.showerror("Error", "Please fill in all fields.")

# Function to view leads
def view_leads():
    with open(LEADS_FILE, 'r') as file:
        leads = json.load(file)

    if leads:
        leads_list.delete(1.0, tk.END)  # Clear previous entries
        for lead in leads:
            leads_list.insert(tk.END, f"Name: {lead['name']}\nEmail: {lead['email']}\nPhone: {lead['phone']}\n\n")
    else:
        messagebox.showinfo("No Leads", "No leads found.")

# Function to update a lead
def update_lead():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    if name and email and phone:
        with open(LEADS_FILE, 'r') as file:
            leads = json.load(file)

        updated = False
        for lead in leads:
            if lead['name'] == name:
                lead['email'] = email
                lead['phone'] = phone
                updated = True
                break

        if updated:
            with open(LEADS_FILE, 'w') as file:
                json.dump(leads, file, indent=4)
            messagebox.showinfo("Success", "Lead updated successfully!")
            clear_fields()
        else:
            messagebox.showerror("Error", "Lead not found.")
    else:
        messagebox.showerror("Error", "Please fill in all fields.")

# Function to delete a lead
def delete_lead():
    name = name_entry.get()

    if name:
        with open(LEADS_FILE, 'r') as file:
            leads = json.load(file)

        leads = [lead for lead in leads if lead['name'] != name]

        with open(LEADS_FILE, 'w') as file:
            json.dump(leads, file, indent=4)

        messagebox.showinfo("Success", "Lead deleted successfully!")
        clear_fields()
    else:
        messagebox.showerror("Error", "Please enter the lead name to delete.")

# Function to clear input fields
def clear_fields():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

# Main window
root = tk.Tk()
root.title("Simple CRM for Leads")

# Set background color to red
root.config(bg="red")

# Labels and input fields with customized colors
name_label = tk.Label(root, text="Name:", bg="red", fg="white")
name_label.grid(row=0, column=0, padx=10, pady=10)
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1, padx=10, pady=10)

email_label = tk.Label(root, text="Email:", bg="red", fg="white")
email_label.grid(row=1, column=0, padx=10, pady=10)
email_entry = tk.Entry(root)
email_entry.grid(row=1, column=1, padx=10, pady=10)

phone_label = tk.Label(root, text="Phone:", bg="red", fg="white")
phone_label.grid(row=2, column=0, padx=10, pady=10)
phone_entry = tk.Entry(root)
phone_entry.grid(row=2, column=1, padx=10, pady=10)

# Buttons with blue background and white text
add_button = tk.Button(root, text="Add Lead", command=add_lead, bg="blue", fg="white")
add_button.grid(row=3, column=0, padx=10, pady=10)

view_button = tk.Button(root, text="View Leads", command=view_leads, bg="blue", fg="white")
view_button.grid(row=3, column=1, padx=10, pady=10)

update_button = tk.Button(root, text="Update Lead", command=update_lead, bg="blue", fg="white")
update_button.grid(row=4, column=0, padx=10, pady=10)

delete_button = tk.Button(root, text="Delete Lead", command=delete_lead, bg="blue", fg="white")
delete_button.grid(row=4, column=1, padx=10, pady=10)

# Text box to display leads with red background and white text
leads_list = tk.Text(root, height=10, width=40, bg="darkred", fg="white")
leads_list.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

# Start the GUI
root.mainloop()
