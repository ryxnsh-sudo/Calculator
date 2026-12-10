
import tkinter as tk

root = tk.Tk()

root.title("Calculator")
root.geometry("350x500")
root.configure(bg="#1e1e2e")

# Create the display
display = tk.Label(
    root,
    text="",
    font=("Arial", 30),
    bg="#1e1e2e",
    fg="white"
)

display.pack(pady=30)

# Create a frame for calculator buttons
button_frame = tk.Frame(root, bg="#1e1e2e")
button_frame.pack()

def button_click(number):
    current = display.cget("text")

    if current == 0:
        display.configure(text=number)
    else:
        new_value = current + number
        display.configure(text=new_value)

button7 = tk.Button(button_frame, text="7", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("7"), width=2)
button8 = tk.Button(button_frame, text="8", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("8"), width=2)
button9 = tk.Button(button_frame, text="9", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("9"), width=2)
button4 = tk.Button(button_frame, text="4", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("4"), width=2)
button5 = tk.Button(button_frame, text="5", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("5"), width=2)
button6 = tk.Button(button_frame, text="6", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("6"), width=2)
button1 = tk.Button(button_frame, text="1", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("1"), width=2)
button2 = tk.Button(button_frame, text="2", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("2"), width=2)
button3 = tk.Button(button_frame, text="3", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("3"), width=2)
button_multi = tk.Button(button_frame, text="X", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("X"), width=2)
button_div = tk.Button(button_frame, text="÷", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("÷"), width=2)
button_add = tk.Button(button_frame, text="+", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("+"), width=2)
button_sub = tk.Button(button_frame, text="-", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("-"), width=2)
button_decimal = tk.Button(button_frame, text=".", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("."), width=2)
button_equal = tk.Button(button_frame, text="=", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click(""), width=2)
button_clear = tk.Button(button_frame, text="C", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click(""), width=2)




button7.grid(row=1, column=0)
button8.grid(row=1, column=1)
button9.grid(row=1, column=2)
button4.grid(row=2, column=0)
button5.grid(row=2, column=1)
button6.grid(row=2, column=2)
button1.grid(row=3, column=0)
button2.grid(row=3, column=1)
button3.grid(row=3, column=2)
button_multi.grid(row=0, column=3)
button_div.grid(row=1, column=3)
button_add.grid(row=2, column=3)
button_sub.grid(row=3, column=3)
button_decimal.grid(row=0, column=2)
button_equal.grid(row=0, column=1)
button_clear.grid(row=0, column=0)

root.mainloop()
