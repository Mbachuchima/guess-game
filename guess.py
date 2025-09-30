import tkinter as tk
import random


root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x250")


secret_number = random.randint(1, 10)


label = tk.Label(root, text="Guess a number between 1 and 10", font=("Arial", 12))
label.pack(pady=10)


entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=5)


result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)


def check_guess():
    try:
        guess = int(entry.get())  
        if guess < secret_number:
            result_label.config(text="Too low! Try again.")
        elif guess > secret_number:
            result_label.config(text="Too high! Try again.")
        else:
            result_label.config(text="🎉 Correct! You guessed it!",fg="green")
    except ValueError:
        result_label.config(text="Please enter a valid number.",fg='red')


def play_again():
    global secret_number
    secret_number = random.randint(1, 10)  
    entry.delete(0, tk.END) 
    result_label.config(text="")  


button = tk.Button(root, text="Check Guess", font=("Arial", 12), command=check_guess, bg="green")
button.pack(pady=5)

play_button = tk.Button(root, text="Play Again", font=("Arial", 12), command=play_again)
play_button.pack(pady=5)


root.mainloop()
