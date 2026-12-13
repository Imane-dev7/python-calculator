import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("320x480")
window.configure(bg="#fce4ec")
window.resizable(False, False)

label_small = tk.Label(window, text="Your Math Assistant", font=("Arial", 10, "bold"), bg="#fce4ec", fg="#ad1457")
label_small.pack(pady=(20, 0))

label_big = tk.Label(window, text="Calculator", font=("Arial", 24, "bold"), bg="#fce4ec", fg="#880e4f")
label_big.pack()

display = tk.Entry(window, font=("Arial", 28), justify="right", bg="#ad1457", fg="white", insertbackground="white", bd=0)
display.pack(fill="x", padx=20, pady=20, ipady=20)

def press(value):
    display.insert(tk.END, value)

frame = tk.Frame(window, bg="#fce4ec")
frame.pack()

buttons = ["7", "8", "9", "4", "5", "6", "1", "2", "3", "0", "."]

row = 0
col = 0

for text in buttons:
    button = tk.Button(frame, text=text, font=("Arial", 16, "bold"), width=4,
                       bg="#f8bbd0", fg="#880e4f", bd=0,
                       command=lambda t=text: press(t))
    button.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col == 3:
        col = 0
        row += 1

def clear():
    display.delete(0, tk.END)

def calculate():
    text = display.get()
    allowed = "0123456789.+-*/"
    for character in text:
        if character not in allowed:
            display.delete(0, tk.END)
            display.insert(0, "Error")
            return
    try:
        result = eval(text)
    except Exception:
        result = "Error"
    display.delete(0, tk.END)
    display.insert(0, result)

operators = ["/", "*", "-", "+"]

for index, symbol in enumerate(operators):
    button = tk.Button(frame, text=symbol, font=("Arial", 16, "bold"), width=4,
                       bg="#f48fb1", fg="white", bd=0,
                       command=lambda s=symbol: press(s))
    button.grid(row=index, column=3, padx=5, pady=5)

clear_button = tk.Button(frame, text="C", font=("Arial", 16, "bold"), width=4,
                         bg="#ec407a", fg="white", bd=0, command=clear)
clear_button.grid(row=4, column=0, padx=5, pady=5)

equal_button = tk.Button(frame, text="=", font=("Arial", 16, "bold"),
                         bg="#ad1457", fg="white", bd=0, command=calculate)
equal_button.grid(row=4, column=1, columnspan=3, sticky="ew", padx=5, pady=5)      
window.mainloop()        