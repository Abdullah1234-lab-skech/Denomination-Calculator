from tkinter import*
from tkinter import messagebox
from datetime import datetime
window = Tk()
window.title('Age Calculator')
window.geometry('400x400')
window.configure(bg='green')
label = Label(window , text = 'Welcome to Age Calculator! Here you provide your birth year, and I will calculate your age for you.', bg = 'green')
label.place(relx=0.5 , y=20 , anchor = CENTER)
entry = Entry(window)
def calculate_age():
        birth_year = int(entry.get())
        current_year = datetime.now().year
        age = current_year - birth_year
        messagebox.showinfo('Age Result', 'If you were born in {0}, your age is {1} years old.'.format(birth_year , age))
button = Button(window , text = 'Calculate Age' , command=calculate_age , bg = 'white' , fg = 'green')
label1 = Label(window , text = ' Enter your birth year ' , bg = 'green' , fg = 'white')
label1.place(x=50 , y=60)
entry.place(x=200 , y=60)
button.place(x=150 , y=100)
window.mainloop()