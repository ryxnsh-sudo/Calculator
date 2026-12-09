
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

button1 = tk.Button(button_frame, text="7", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("7"))
button2 = tk.Button(button_frame, text="8", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("8"))
button3 = tk.Button(button_frame, text="9", font=("Arial", 30), bg="#1e1e2e", fg = "white", command=lambda: button_click("9"))

button1.grid(row=0, column=0)
button2.grid(row=0, column=1)
button3.grid(row=0, column=2)

root.mainloop()
