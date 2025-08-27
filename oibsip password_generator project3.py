import tkinter as tk
import random
import string

def generate_password():
    global generated_password
    try:
        length = int(length_entry.get())  # Get length as number
    except ValueError:
        password_label.config(text="Enter a valid number for length!")
        generated_password = ""
        return
    
    # Character sets
    characters = ""
    if var_letters.get():
        characters += string.ascii_letters
    if var_numbers.get():
        characters += string.digits
    if var_symbols.get():
        characters += string.punctuation
    
    if not characters:
        password_label.config(text="Select at least one character type!")
        generated_password = ""
        return

    # Generate password
    generated_password = ''.join(random.choice(characters) for _ in range(length))
    password_label.config(text=f"Generated: {generated_password}")

def copy_to_clipboard():
    if generated_password:
        root.clipboard_clear()
        root.clipboard_append(generated_password)
        root.update()
        password_label.config(text="✅ Password copied to clipboard!")
    else:
        password_label.config(text="❌ No password to copy!")

# GUI setup
root = tk.Tk()
root.title("Password Generator")

generated_password = ""  # Global variable to store last generated password

tk.Label(root, text="Password Length:").pack()
length_entry = tk.Entry(root)
length_entry.pack()

var_letters = tk.BooleanVar(value=True)
var_numbers = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Letters", variable=var_letters).pack()
tk.Checkbutton(root, text="Numbers", variable=var_numbers).pack()
tk.Checkbutton(root, text="Symbols", variable=var_symbols).pack()

tk.Button(root, text="Generate Password", command=generate_password).pack(pady=5)
tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard).pack(pady=5)

password_label = tk.Label(root, text="")
password_label.pack()

root.mainloop()
