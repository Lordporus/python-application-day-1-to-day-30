import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk

# Define file categories with corresponding extensions
file_categories = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.xls', '.xlsx', '.ppt', '.pptx'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov', '.wmv'],
    'Audios': ['.mp3', '.wav', '.flac', '.aac', '.ogg'],
    'Archives': ['.zip', '.tar', '.rar', '.gz', '.7z'],
    'Code': ['.py', '.js', '.html', '.css', '.cpp', '.java']
}

def organize_files(directory, progress_label):
    # Get a list of all files in the directory
    files = os.listdir(directory)
    
    # Create directories for each category if they don't exist
    for category in file_categories:
        category_dir = os.path.join(directory, category)
        if not os.path.exists(category_dir):
            os.makedirs(category_dir)
    
    # Loop through each file and move it to the appropriate category folder
    for i, file in enumerate(files):
        file_path = os.path.join(directory, file)
        
        # Check if it's a file and not a directory
        if os.path.isfile(file_path):
            # Get the file extension
            _, file_extension = os.path.splitext(file)
            
            # Find the category for the file based on its extension
            for category, extensions in file_categories.items():
                if file_extension.lower() in extensions:
                    # Create the destination path
                    destination_dir = os.path.join(directory, category, file)
                    
                    # Move the file
                    shutil.move(file_path, destination_dir)
                    progress_label.config(text=f'Moved: {file} -> {category}')
                    progress_label.update()
                    break

    # Show a message box when organizing is complete
    messagebox.showinfo("Success", "File organization complete!")

# Create the GUI application
def create_gui():
    # Initialize the main window
    root = tk.Tk()
    root.title("File Organizer")
    root.geometry("400x300")
    root.config(bg="#2E2E2E")  # Background color (dark gray)

    # Set up a frame for layout
    frame = tk.Frame(root, bg="#2E2E2E")
    frame.pack(padx=20, pady=20)

    # Create a label for instructions
    label = tk.Label(frame, text="Select a folder to organize:", font=("Helvetica", 14), fg="white", bg="#2E2E2E")
    label.pack(pady=10)

    # Create a button to open file explorer and select directory
    def browse_directory():
        directory = filedialog.askdirectory()
        if directory:
            entry.delete(0, tk.END)
            entry.insert(0, directory)

    browse_button = tk.Button(frame, text="Browse", font=("Helvetica", 12), fg="white", bg="#007BFF", command=browse_directory)
    browse_button.pack(pady=10)

    # Create an entry field to show the selected directory
    entry = tk.Entry(frame, font=("Helvetica", 12), width=30, fg="black", bg="#F5F5F5")
    entry.pack(pady=10)

    # Create a progress label to show progress during file movement
    progress_label = tk.Label(frame, text="", font=("Helvetica", 12), fg="#FFD700", bg="#2E2E2E")
    progress_label.pack(pady=10)

    # Create a button to start the file organization process
    def start_organization():
        directory = entry.get()
        if not directory:
            messagebox.showwarning("Input Error", "Please select a valid directory.")
            return
        organize_files(directory, progress_label)

    organize_button = tk.Button(frame, text="Organize Files", font=("Helvetica", 12), fg="white", bg="#28A745", command=start_organization)
    organize_button.pack(pady=20)

    # Run the application
    root.mainloop()

# Run the GUI
create_gui()
