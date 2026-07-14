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
generate_password()