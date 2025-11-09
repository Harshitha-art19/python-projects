from tkinter import *

# Create main window
root = Tk()
root.title("Python Calculator")
root.geometry("340x500")
root.resizable(False, False)
root.configure(bg="#222831")

# Entry field
entry = Entry(root, width=16, borderwidth=3, font=('Arial', 28), justify=RIGHT, bg="#EEEEEE")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=10)

# Functionality
def button_click(number):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(0, current + str(number))

def button_clear():
    entry.delete(0, END)

def button_equal():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, END)
        entry.insert(0, "Error")

# Button style
btn_font = ('Arial', 18, 'bold')
btn_color = "#00ADB5"
btn_text_color = "white"
btn_width = 5
btn_height = 2

# Buttons layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
]

# Create number and operation buttons
for (text, row, col) in buttons:
    if text == 'C':
        Button(root, text=text, width=btn_width, height=btn_height, bg="red", fg="white",
               font=btn_font, command=button_clear).grid(row=row, column=col, padx=5, pady=5)
    else:
        Button(root, text=text, width=btn_width, height=btn_height, bg=btn_color, fg=btn_text_color,
               font=btn_font, command=lambda t=text: button_click(t)).grid(row=row, column=col, padx=5, pady=5)

# Equal button (big and centered)
Button(root, text="=", width=22, height=2, bg="#393E46", fg="white",
       font=('Arial', 18, 'bold'), command=button_equal).grid(row=5, column=0, columnspan=4, pady=10)

root.mainloop()
