from tkinter import*
from tkinter import messagebox
window=Tk()
window.title('Length Converter App')
window.geometry('400x400')
window.configure(bg='light yellow') 
label = Label(window, text = 'Enter length in inch:', bg = 'light yellow' , fg = 'black')
entry=Entry(window)
button=Button(window, text = 'Convert to cm', bg = 'light blue', fg = 'black', command = lambda: convertion_from_inch_to_cm())
label.pack(pady=20) 
entry.pack(pady=10)
button.pack(pady=20)
def convertion_from_inch_to_cm():
    try:
        inch = float(entry.get())
        cm = inch * 2.54
        messagebox.showinfo('Result', f'inch in cm is: {cm}') 
    except ValueError:
        messagebox.showerror('Error', 'Please enter a valid number')
window.mainloop()