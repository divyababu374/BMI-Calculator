import tkinter as tk
from tkinter import messagebox

# Function to calculate BMI
def calculate_bmi():
    try:
        name = name_entry.get()
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        if weight <= 0 or height_cm <= 0:
            messagebox.showerror("Error", "Enter valid positive values")
            return

        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        # Determine category and tips
        if bmi < 18.5:
            category = "Underweight 🌼"
            tip = "Tip: Eat more protein, nuts, milk and healthy calories."
            color = "#FFF176"
        elif bmi < 24.9:
            category = "Normal Weight 😊"
            tip = "Tip: Maintain balanced diet and regular exercise."
            color = "#81C784"
        elif bmi < 29.9:
            category = "Overweight ⚠"
            tip = "Tip: Reduce junk food and increase physical activity."
            color = "#FFB74D"
        else:
            category = "Obese 🚨"
            tip = "Tip: Follow healthy diet plan and regular workouts."
            color = "#E57373"

        result_text = f"{name}'s BMI: {round(bmi,2)}\nCategory: {category}\n\n{tip}"

        result_label.config(text=result_text, bg=color)

    except:
        messagebox.showerror("Invalid Input", "Please enter valid numbers")


# Clear fields
def clear_fields():
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(text="", bg="white")


# Main Window
window = tk.Tk()
window.title("🌸 Colorful BMI Calculator")
window.geometry("500x450")
window.config(bg="#F8BBD0")  # pink background

# Title
title = tk.Label(
    window,
    text="💖 BMI Health Checker 💖",
    font=("Arial",20,"bold"),
    bg="#64B5F6",  # blue
    fg="white",
    pady=10
)
title.pack(fill="x")

# Input Frame (small box)
input_frame = tk.Frame(window, bg="white", bd=3, relief="ridge")
input_frame.pack(pady=20)

tk.Label(input_frame, text="👩 Name", bg="white", font=("Arial",12)).grid(row=0,column=0,padx=10,pady=10)
name_entry = tk.Entry(input_frame)
name_entry.grid(row=0,column=1,padx=10)

tk.Label(input_frame, text="⚖ Weight (kg)", bg="white", font=("Arial",12)).grid(row=1,column=0,padx=10,pady=10)
weight_entry = tk.Entry(input_frame)
weight_entry.grid(row=1,column=1,padx=10)

tk.Label(input_frame, text="📏 Height (cm)", bg="white", font=("Arial",12)).grid(row=2,column=0,padx=10,pady=10)
height_entry = tk.Entry(input_frame)
height_entry.grid(row=2,column=1,padx=10)

# Buttons
button_frame = tk.Frame(window, bg="#F8BBD0")
button_frame.pack()

calc_btn = tk.Button(
    button_frame,
    text="✨ Calculate BMI",
    command=calculate_bmi,
    bg="#FFEB3B",  # yellow
    font=("Arial",12,"bold"),
    padx=10
)
calc_btn.grid(row=0,column=0,padx=10,pady=10)

clear_btn = tk.Button(
    button_frame,
    text="🧹 Clear",
    command=clear_fields,
    bg="#90CAF9",  # light blue
    font=("Arial",12,"bold"),
    padx=10
)
clear_btn.grid(row=0,column=1,padx=10,pady=10)

# Result Box
result_frame = tk.Frame(window, bg="white", bd=3, relief="ridge")
result_frame.pack(pady=20)

result_label = tk.Label(
    result_frame,
    text="Enter details to see your BMI result",
    font=("Arial",13,"bold"),
    bg="white",
    width=40,
    height=5,
    wraplength=350,
    justify="center"
)
result_label.pack(padx=10,pady=10)

window.mainloop()