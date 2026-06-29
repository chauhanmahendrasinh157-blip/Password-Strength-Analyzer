import tkinter as tk
from tkinter import messagebox, ttk
import random
import string
import pyperclip

# -------------------------------
# Password Strength Function
# -------------------------------

def check_strength():

    password = password_entry.get()

    length_label.config(
    text=f"Password Length: {len(password)}"
    )

    score = 0
    tips = [] 

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters")

    if any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Add an uppercase letter")

    if any(c.islower() for c in password):
        score += 1
    else:
        tips.append("Add a lowercase letter")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Add a number")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        tips.append("Add a special character")

    if score <= 2:
        result_label.config(
            text="Weak Password",
            fg="red"
        )

    elif score <= 4:
        result_label.config(
            text="Medium Password",
            fg="orange"
        )

    else:
        result_label.config(
            text="Strong Password",
            fg="green"
        )

    if score <= 2:
        progress["value"] = 30
        progress.configure(style="red.Horizontal.TProgressbar")

    elif score <= 4:
        progress["value"] = 60
        progress.configure(style="orange.Horizontal.TProgressbar")

    else:
        progress["value"] = 100
        progress.configure(style="green.Horizontal.TProgressbar")

    if tips:
        messagebox.showinfo(
            "Security Tips",
            "\n".join(tips)
        )

# -------------------------------
# Password Generator
# -------------------------------

def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = "".join(
        random.choice(characters)
        for i in range(12)
    )

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    result_label.config(
        text="Strong Password Generated",
        fg="green"
    )


# -------------------------------
# Clear Function
# -------------------------------

def clear_password():

    password_entry.delete(0, tk.END)

    result_label.config(
        text=""
    )


# -------------------------------
# Show / Hide Password
# -------------------------------

def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_btn.config(text="Hide Password")

    else:
        password_entry.config(show="*")
        show_btn.config(text="Show Password")

def copy_password():
    password = password_entry.get()

    if password:
        pyperclip.copy(password)
        messagebox.showinfo("Success", "Password Copied Successfully!")
    else:
        messagebox.showwarning("Warning", "No Password to Copy")

# -------------------------------
# GUI WINDOW
# -------------------------------

root = tk.Tk()

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "red.Horizontal.TProgressbar",
    troughcolor="white",
    background="red"
)

style.configure(
    "orange.Horizontal.TProgressbar",
    troughcolor="white",
    background="orange"
)

style.configure(
    "green.Horizontal.TProgressbar",
    troughcolor="white",
    background="green"
)

root.title("CyberShield")
root.geometry("500x500")
root.configure(bg="lightblue")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="CyberShield\nPassword Strength Analyzer",
    font=("Arial", 18, "bold"),
    bg="lightblue",
    fg="darkblue"
)

title.pack(pady=20)

# Password Label
label = tk.Label(
    root,
    text="Enter Password",
    font=("Arial", 12),
    bg="lightblue"
)

label.pack()

# Password Entry
password_entry = tk.Entry(
    root,
    width=30,
    show="*",
    font=("Arial", 12)
)

password_entry.pack(pady=10)

length_label = tk.Label(
    root,
    text="Password Length: 0",
    font=("Arial", 10),
    bg="lightblue"
)
length_label.pack()

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=250,
    mode="determinate"
)
progress.pack(pady=5)

# Check Button
check_btn = tk.Button(
    root,
    text="Check Strength",
    command=check_strength,
    width=20,
    bg="green",
    fg="white"
)

check_btn.pack(pady=5)

# Generate Button
generate_btn = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    width=20,
    bg="blue",
    fg="white"
)

generate_btn.pack(pady=5)

# Show/Hide Button
show_btn = tk.Button(
    root,
    text="Show Password",
    command=toggle_password,
    width=20
)

show_btn.pack(pady=5)

# Clear Button
clear_btn = tk.Button(
    root,
    text="Clear",
    command=clear_password,
    width=20,
    bg="orange"
)

clear_btn.pack(pady=5)
copy_btn = tk.Button(
    root,
    text="Copy Password",
    command=copy_password,
    width=20,
    bg="purple",
    fg="white"
)

copy_btn.pack(pady=5)

# Result Label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="lightblue"
)

result_label.pack(pady=20)

# Footer
footer = tk.Label(
    root,
    text="Developed by Hardipsinh Chauhan",
    bg="lightblue",
    font=("Arial", 10)
)

footer.pack(side="bottom", pady=10)

root.mainloop()

