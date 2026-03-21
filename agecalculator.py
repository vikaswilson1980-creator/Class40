import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        # Date of birth object
        dob = datetime(year, month, day)

        # Current date
        today = datetime.today()

        # Calculate age
        age = today.year - dob.year

        # Adjust if birthday has not occurred this year
        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1

        result_label.config(text=f"Present Age: {age} years")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers for day, month, and year.")

# Create main window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x250")

# Heading
tk.Label(root, text="Enter Date of Birth", font=("Arial", 14)).pack(pady=10)

# Day input
tk.Label(root, text="Day").pack()
entry_day = tk.Entry(root)
entry_day.pack()

# Month input
tk.Label(root, text="Month").pack()
entry_month = tk.Entry(root)
entry_month.pack()

# Year input
tk.Label(root, text="Year").pack()
entry_year = tk.Entry(root)
entry_year.pack()

# Calculate button
tk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

# Run the application
root.mainloop()