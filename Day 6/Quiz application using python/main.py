import tkinter as tk
from tkinter import messagebox
import requests
import random
import time
from tkinter import PhotoImage

# Global variables
current_question = 0
score = 0
questions = []

# Categories from Open Trivia Database
categories = {
    'General Knowledge': 9,
    'Science & Nature': 17,
    'Science: Computers': 18,
    'Science: Gadgets': 30,
    'Entertainment: Video Games': 15,
    'Entertainment: Film': 11
}

def fetch_questions(category, difficulty, num_questions=5):
    url = f'https://opentdb.com/api.php?amount={num_questions}&category={category}&difficulty={difficulty}&type=multiple'
    
    try:
        response = requests.get(url)  # Send GET request to OTDB API
        data = response.json()  # Convert the response to JSON format

        if 'results' not in data:
            raise ValueError(f"Error fetching questions: {data.get('error', 'Unknown error')}")

        questions_list = []  # List to store fetched questions

        for q in data['results']:
            options = q['incorrect_answers'] + [q['correct_answer']]  # Incorrect + correct options
            random.shuffle(options)  # Shuffle options to randomize the order

            # Ensure the correct answer index is found
            correct_index = options.index(q['correct_answer']) + 1  # 1-based index

            question = {
                'question': q['question'],
                'options': options,
                'correct': correct_index
            }
            questions_list.append(question)

        return questions_list  # Return the list of questions
    
    except Exception as e:
        print(f"Error: {e}")
        return []

def start_quiz(category, difficulty, time_limit):
    global current_question, score, questions
    questions = fetch_questions(categories[category], difficulty)  # Fetch questions dynamically
    
    if not questions:
        messagebox.showerror("Error", "No questions were fetched. Try again.")
        return
    
    current_question = 0
    score = 0
    start_time = time.time()
    
    show_question()

def show_question():
    global current_question

    if current_question < len(questions):
        question = questions[current_question]
        question_text = question['question']
        options = question['options']
        
        question_label.config(text=question_text)

        # Create buttons for options
        for i in range(4):
            option_buttons[i].config(text=options[i], state="normal", bg="#8B4513", fg="white", font=("Arial", 12))

        start_timer()  # Start timer for the question
    else:
        end_quiz()

def start_timer():
    global time_limit
    time_left = time_limit
    timer_label.config(text=f"Time left: {time_left} sec", bg="#F4A261", fg="black", font=("Arial", 12))
    
    def countdown():
        nonlocal time_left
        if time_left > 0:
            time_left -= 1
            timer_label.config(text=f"Time left: {time_left} sec")
            root.after(1000, countdown)
        else:
            next_question()

    countdown()

def next_question():
    global current_question
    current_question += 1
    show_question()

def answer_selected(option_index):
    global score, current_question
    question = questions[current_question]
    if option_index + 1 == question['correct']:
        score += 1
    next_question()

def end_quiz():
    messagebox.showinfo("Quiz Over", f"Your score is: {score}")
    root.quit()

def subject_selected():
    # Pop-up for time limit
    time_window = tk.Toplevel(root)
    time_window.title("Select Time Limit")

    tk.Label(time_window, text="Select time per question:", font=("Arial", 12), bg="#E9C46A").pack(pady=10)

    time_limits = [10, 15, 20]
    for time_limit in time_limits:
        button = tk.Button(time_window, text=f"{time_limit} seconds", command=lambda time_limit=time_limit: start_quiz_from_time_window(time_window, time_limit), bg="#8B4513", fg="white")
        button.pack(pady=5)

def start_quiz_from_time_window(time_window, time_limit):
    time_window.destroy()
    subject = subject_var.get()
    difficulty = difficulty_var.get()
    start_quiz(subject, difficulty, time_limit)  # Pass time_limit here

# Create the main window
root = tk.Tk()
root.title("Quiz Application")
root.geometry("600x600")

# Set background image
try:
    background_img = PhotoImage(file="C:/Users/Sachin/OneDrive/Desktop/Githubprojectsssssss/Day 6/Quiz application using python/Elegant-Pattern-PNG-Picture.png")  # Path to your background image file
    background_label = tk.Label(root, image=background_img)
    background_label.place(relwidth=1, relheight=1)  # Cover the entire window
except Exception as e:
    print(f"Error loading background image: {e}")

# Frame for content to overlay on top of the background image
content_frame = tk.Frame(root, bg="#264653", bd=5)
content_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.9, relheight=0.8)

# Dropdown menu for subject selection
subject_var = tk.StringVar()
subject_var.set('General Knowledge')  # Default value
subject_menu = tk.OptionMenu(content_frame, subject_var, *categories.keys())
subject_menu.config(font=("Arial", 14), bg="#8B4513", fg="white")
subject_menu.pack(pady=20)

# Dropdown menu for difficulty selection
difficulty_var = tk.StringVar()
difficulty_var.set('easy')  # Default value
difficulty_menu = tk.OptionMenu(content_frame, difficulty_var, 'easy', 'medium', 'hard')
difficulty_menu.config(font=("Arial", 14), bg="#8B4513", fg="white")
difficulty_menu.pack(pady=20)

# Start button
start_button = tk.Button(content_frame, text="Start Quiz", command=subject_selected, bg="#8B4513", fg="white", font=("Arial", 16))
start_button.pack(pady=20)

# Label for displaying the question
question_label = tk.Label(content_frame, text="", font=("Arial", 16), wraplength=400, bg="#264653", fg="white")
question_label.pack(pady=20)

# Buttons for options
option_buttons = []
for i in range(4):
    button = tk.Button(content_frame, text="", font=("Arial", 12), command=lambda i=i: answer_selected(i), bg="#8B4513", fg="white")
    button.pack(pady=5, fill="x")
    option_buttons.append(button)

# Timer label
timer_label = tk.Label(content_frame, text="", font=("Arial", 12), bg="#F4A261", fg="black")
timer_label.pack(pady=10)

root.mainloop()
