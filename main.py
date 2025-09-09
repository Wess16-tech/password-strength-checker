from tkinter import *

window = Tk()
window.title("Password strength checker")
window.geometry("400x400")
window.config(bg="white")

def check_password_strength():
    password = entry.get()

    if len(password) <= 5:
        result_label.config(text="Weak Password", fg="red")
    elif len(password) > 6 and len(password) <= 8:
        result_label.config(text="Moderate Password", fg="yellow")
    elif len(password) > 8 and len(password) <= 12:
        result_label.config(text="Strong Password", fg="lightgreen")
    elif len(password) > 12:
        result_label.config(text="Very Strong Password", fg="darkgreen")
    else:
        result_label.config(text="Invalid Password", fg="black")

label = Label(window, text="Enter your password:", bg="white", font=("Arial", 14))
label.pack(pady=20)

entry = Entry(window, show="*", font=("Arial", 14))
entry.pack(pady=10)

check_button = Button(window, text="Check Strength", command=check_password_strength, font=("Arial", 14))
check_button.pack(pady=10)

result_label = Label(window, text="", bg="white", font=("Arial", 14))
result_label.pack(pady=20)

window.mainloop()