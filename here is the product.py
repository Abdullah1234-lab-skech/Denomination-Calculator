from tkinter import*
from tkinter import messagebox 
window = Tk() 
window.title('Product Calculator')
window.geometry('400x400')
window.configure(bg='blue') 
label = Label(window , text = 'welcome to Product Calculator here you give two numbers and l will multiply them for you :)', bg = 'blue')
label.place(relx=0.5 , y=20 , anchor = CENTER)
entry1 = Entry(window) 
entry2 = Entry(window)
def calculate():
        number1 = int(entry1.get()) 
        number2 = int(entry2.get()) 
        product = number1 * number2
        messagebox.showinfo('Product result', 'The product of {0} and {1} is {2}'.format(number1 , number2 , product))
button = Button(window , text = 'Calculate Product' , command=calculate , bg = 'white' , fg = 'blue')
label1 = Label(window , text = ' Enter first number ' , bg = 'blue' , fg = 'white')
label2 = Label(window , text = ' Enter second number ' , bg = 'blue' , fg = 'white')
label1.place(x=50 , y=60)
entry1.place(x=200 , y=60)
label2.place(x=50 , y=100)  
entry2.place(x=200 , y=100)
button.place(x=150 , y=140)
window.mainloop()