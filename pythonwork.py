# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 18:50:30 2025

@author: mmous
"""

import tkinter as tk
import math

# Main window
root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("800x600")
root.attributes('-fullscreen', True)  # Fullscreen

# Entry widget for input/output
entry = tk.Entry(root, font=('Arial', 28), borderwidth=5, relief='flat', justify='right')
entry.grid(row=0, column=0, columnspan=6, ipadx=8, ipady=25, pady=20, padx=20, sticky='nsew')

# Make grid cells resize proportionally
for i in range(6):
    root.columnconfigure(i, weight=1)
for i in range(7):
    root.rowconfigure(i, weight=1)

# Handle button press
def button_click(symbol):
    entry.insert(tk.END, symbol)

# Clear input
def clear():
    entry.delete(0, tk.END)

# Delete last character
def delete():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

# Evaluate expression safely
def evaluate():
    try:
        expression = entry.get()
        # Replace math functions with correct calls
        expression = expression.replace('sin', 'math.sin')
        expression = expression.replace('cos', 'math.cos')
        expression = expression.replace('tan', 'math.tan')
        expression = expression.replace('log', 'math.log10')
        expression = expression.replace('ln', 'math.log')
        expression = expression.replace('√', 'math.sqrt')
        expression = expression.replace('^', '**')
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception as e:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout and labels
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3), ('sin', 1, 4), ('cos', 1, 5),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3), ('tan', 2, 4), ('√', 2, 5),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3), ('log', 3, 4), ('ln', 3, 5),
    ('0', 4, 0), ('.', 4, 1), ('^', 4, 2), ('+', 4, 3), ('(', 4, 4), (')', 4, 5),
    ('C', 5, 0), ('DEL', 5, 1), ('=', 5, 2, 4),
    ('Exit', 6, 0, 6)
]

# Create and place buttons
for button in buttons:
    text = button[0]
    row = button[1]
    col = button[2]
    colspan = button[3] if len(button) == 4 else 1

    if text == '=':
        action = evaluate
    elif text == 'C':
        action = clear
    elif text == 'DEL':
        action = delete
    elif text == 'Exit':
        action = root.destroy
    else:
        action = lambda x=text: button_click(x)

    btn = tk.Button(
        root, text=text, font=('Arial', 20), command=action,
        bg='#f0f0f0', relief='raised', bd=2
    )
    btn.grid(row=row, column=col, columnspan=colspan, sticky='nsew', padx=5, pady=5)

# Escape key to exit fullscreen
def exit_fullscreen(event=None):
    root.attributes('-fullscreen', False)

root.bind("<Escape>", exit_fullscreen)

# Run the application
root.mainloop()
