import tkinter as tk

root = tk.Tk()

root.title("Calculator")
root.geometry("350x600")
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

first_number = None
operator = None

def button_click(number):
    current = display.cget("text")

    if current == "0" or current == "":
        display.configure(text=number)
    else:
        display.configure(text=current + number)

def clear_display():
    global first_number, operator

    display.configure(text="0")

    first_number = None
    operator = None

def decimal_click():
    current = display.cget("text")

    if "." not in current:
        display.configure(text=current + ".")

def operator_click(op):
    global first_number, operator

    if operator is not None:
        calculate()

    first_number = float(display.cget("text"))
    operator = op
    display.configure(text="0")

def calculate():
    global first_number, operator

    second_number = float(display.cget("text"))

    if operator == "/" and second_number == 0:
        display.configure(text="Error:Div By Zero")
        return

    if operator == "+":
        result = first_number+second_number
    elif operator == "-":
        result = first_number-second_number
    elif operator == "*":
        result = first_number*second_number
    elif operator == "/":
        result = first_number/second_number

    if result.is_integer():
        display.configure(text=str(int(result)))
    else:
        display.configure(text=str(result))

    first_number = result
    operator = None

def percent_click():
    global first_number, operator

    current = display.cget("text")

    if operator == "+" or "-":
        percentage = first_number * current/100

    else:
        percentage = current/100

    display.configure(text=str(percentage))

def backspace():
    current = display.cget("text")

    if current != "0":
        new_value = current[:-1]

    if new_value == "" or new_value == "-":
        new_value = "0"

    display.configure(text=new_value)

def handle_keypress(event):
    key = event.keysym

    if event.char and event.char.isdigit():
        button_click(event.char)

    elif event.char == ".":
        decimal_click()

    elif event.char == "+":
        operator_click("+")

    elif event.char == "-":
        operator_click("-")

    elif event.char == "*":
        operator_click("*")

    elif event.char == "/":
        operator_click("/")

    elif key == "BackSpace":
        backspace()

    elif key == "Return":
        calculate()

    elif key == "Escape":
        clear_display()



#button logic
button7 = tk.Button(button_frame, text="7", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("7"), width=2)
button8 = tk.Button(button_frame, text="8", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("8"), width=2)
button9 = tk.Button(button_frame, text="9", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("9"), width=2)
button4 = tk.Button(button_frame, text="4", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("4"), width=2)
button5 = tk.Button(button_frame, text="5", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("5"), width=2)
button6 = tk.Button(button_frame, text="6", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("6"), width=2)
button1 = tk.Button(button_frame, text="1", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("1"), width=2)
button2 = tk.Button(button_frame, text="2", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("2"), width=2)
button3 = tk.Button(button_frame, text="3", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("3"), width=2)
button0 = tk.Button(button_frame, text="0", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("0"), width=2)
button_db0 = tk.Button(button_frame, text="00", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("00"), width=2)
button_multi = tk.Button(button_frame, text="x", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: operator_click("*"), width=2)
button_div = tk.Button(button_frame, text="÷", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: operator_click("/"), width=2)
button_add = tk.Button(button_frame, text="+", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: operator_click("+"), width=2)
button_sub = tk.Button(button_frame, text="-", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: operator_click("-"), width=2)
button_decimal = tk.Button(button_frame, text=".", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=decimal_click, width=2)
button_equal = tk.Button(button_frame, text="=", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=calculate, width=2)
button_clear = tk.Button(button_frame, text="C", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=clear_display, width=2)
button_percent = tk.Button(button_frame, text="%", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=percent_click, width=2)
button_backspace = tk.Button(button_frame, text="⌫", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=backspace, width=2)



#button placement
button7.grid(row=1, column=0)
button8.grid(row=1, column=1)
button9.grid(row=1, column=2)
button4.grid(row=2, column=0)
button5.grid(row=2, column=1)
button6.grid(row=2, column=2)
button1.grid(row=3, column=0)
button2.grid(row=3, column=1)
button3.grid(row=3, column=2)
button0.grid(row=4, column=0)
button_db0.grid(row=4, column=1)
button_multi.grid(row=0, column=3)
button_div.grid(row=1, column=3)
button_add.grid(row=2, column=3)
button_sub.grid(row=3, column=3)
button_decimal.grid(row=4, column=2)
button_equal.grid(row=4, column=3)
button_clear.grid(row=0, column=0)
button_percent.grid(row=0, column = 1)
button_backspace.grid(row=0, column=2)


root.bind_all("<Key>", handle_keypress)
root.mainloop()