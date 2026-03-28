import tkinter as tk
def convert():
    inch_value = entry.get()
    inch_value = float(inch_value)
    cm_value = inch_value * 2.54
    result.config(text="Centimeters: " + str(cm_value))
window = tk.Tk()
window.title("Length Converter")
label = tk.Label(window, text="Enter length in inches:")
label.pack()
entry = tk.Entry(window)
entry.pack()
button = tk.Button(window, text="Convert", command=convert)
button.pack()
result = tk.Label(window, text="Centimeters: ")
result.pack()
window.mainloop()