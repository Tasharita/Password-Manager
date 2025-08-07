from tkinter import *
from tkinter import messagebox
import random
import pyperclip

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    symbols = ['!','#','$','%','&','(',')','*','+']

    pw_letters = random.randint(8,10)
    pw_symbols = random.randint(2,4)
    pw_numbers = random.randint(2,4)

    # list comprehension
    password_list = (
        [random.choice(letters) for _ in range(pw_letters)] +
        [random.choice(symbols) for _ in range(pw_symbols)] +
        [random.choice(numbers) for _ in range(pw_numbers)]
    )

    random.shuffle(password_list)

    password = "".join(password_list)
    password_field.insert(0,password)
    # copies your password to clipboard, you can paste it to the website
    pyperclip.copy(password)



# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    website = website_field.get()
    contact = contact_field.get()
    password = password_field.get()

    if len(website) == 0 or len(password) == 0 or len(contact):
        messagebox.showinfo(title="Oops", message="Don't leave fields empty")
    else:
        ok = messagebox.askokcancel(title=website, message=f"There are the details entered: \nEmail: {contact}"
                                                           f" \nPassword: {password} \nIs it ok to save?")

        if ok:
            with open("data.txt", "a") as file:
                file.write(f"{website} | {contact} | {password}\n")

            # Clear fields
            website_field.delete(0, END)
            password_field.delete(0, END)
            contact_field.delete(0, END)  # remove if you want to reuse email





# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=20,pady=20)

canvas = Canvas(width=200,height=200)
logo_img=PhotoImage(file="logo.png")
canvas.create_image(100,100,  image=logo_img)
canvas.grid(column=1,row=0)

website_label = Label(text="Website:")
website_label.grid(column=0,row=1)
website_field = Entry(width=40)
website_field.focus()
website_field.grid(column=1,row=1,columnspan=2)

contact_label = Label(text="Email/Username:")
contact_label.grid(column=0,row=2)
contact_field = Entry(width=40)
contact_field.insert(0,"tasha@email")    #if you use one email(keeps it as default), then uncomment
contact_field.grid(column=1,row=2,columnspan=2)

password_label = Label(text="Password:")
password_label.grid(column=0,row=3)
password_field = Entry(width=21)
password_field.grid(column=1,row=3)

generate = Button(text="Generate Password",width=15, command=generate_password)
generate.grid(column=2,row=3)

add_bt = Button(text="Add", width=36, command=save)
add_bt.grid(column=1,row=4,columnspan=2)




window.mainloop()