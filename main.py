import tkinter as tk
from tkinter import messagebox 
import random 
import string
def generate_password():
    length = 10
    characters = (string.ascii_letters +string.digits) 
    password = ""
    for i in range(length):
        password += random.choice(characters)      
    print(password)
    copypassword(password) 
root = tk.Tk()
root.title("Генератор паролей")
label = tk.Label(root,text = "")
label.pack(pady=10)
button = tk.Button (root,text="Сгенерировать пароль",command=lambda:generate_password())
button.pack(pady=11)
def copypassword(password):
    
    if not password:
        return False
    
    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()
#messagebox.showwarning("неправильный пароль!")
root.mainloop()
