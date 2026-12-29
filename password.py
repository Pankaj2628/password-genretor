

from tkinter import *
from tkinter import messagebox
import random
import string

root = Tk()
root.title("Password Generator")
root.geometry("400x350")
root.configure(bg="lightblue")
root.resizable(False, False)

# Generate Password
def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showwarning(
                "Warning",
                "Password length must be at least 4"
            )
            return

        characters = (
            string.ascii_lowercase
            + string.ascii_uppercase
            + string.digits
            + string.punctuation
        )

        password = [
            random.choice(string.ascii_lowercase),
            random.choice(string.ascii_uppercase),
            random.choice(string.digits),
            random.choice(string.punctuation)
        ]

        for i in range(length - 4):
            password.append(random.choice(characters))

        random.shuffle(password)

        result = "".join(password)

        password_entry.delete(0, END)
        password_entry.insert(0, result)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid password length"
        )

# Clear Password
def clear_password():
    length_entry.delete(0, END)
    password_entry.delete(0, END)

# Heading
Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 18, "bold"),
    bg="lightblue"
).pack(pady=20)

# Password Length
Label(
    root,
    text="Enter Password Length:",
    font=("Arial", 12),
    bg="lightblue"
).pack(pady=5)

length_entry = Entry(
    root,
    font=("Arial", 14),
    justify="center"
)
length_entry.pack(pady=5)

# Generate Button
Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    bg="lightgreen",
    command=generate_password
).pack(pady=15)

# Display Password
Label(
    root,
    text="Generated Password:",
    font=("Arial", 12),
    bg="lightblue"
).pack(pady=5)

password_entry = Entry(
    root,
    font=("Arial", 13),
    width=30,
    justify="center"
)
password_entry.pack(pady=5)

# Clear Button
Button(
    root,
    text="Clear",
    font=("Arial", 12),
    bg="tomato",
    command=clear_password
).pack(pady=15)

root.mainloop()
