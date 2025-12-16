from tkinter import*
from tkinter import messagebox
root = Tk() 
root.title('Denomination Counter') 
root.configure(bg = 'Light blue') 
root.geometry('650x400') 
label1 = Label(root, text = 'Hey User! Welcome to Demomination Counter Application', bg = 'Light blue')
label1.place(relx=0.5 , y=340 , anchor=CENTER) 
def msg():
    MsgBox = messagebox.showinfo('Alert!','Do you want to calculate the denomination count this could be a trick or a prank !')
    if MsgBox == 'ok':
        topwin()
button1 = Button(root ,text='Lets get started!',command=msg,bg='blue', fg='white') 
button1.place(x=260 , y=360) 
def topwin():
    top = Toplevel() 
    top.title(' Denominations Calculator')
    top.configure(bg = 'light grey') 
    top.geometry('600x350+50+50') 
    label = Label(top , text =' Enter the total amount', bg = 'light grey', fg = 'black')
    entry= Entry (top)
    l1= Label(top , text='2000', bg='light grey',fg ='black') 
    l2 = Label(top , text = '500', bg = 'light grey', fg ='black') 
    l3 =Label(top , text = '100', bg = 'light grey', fg = 'black') 
    t1 = Entry(top) 
    t2 = Entry(top) 
    t3 = Entry (top) 
    def calculator():
        try:
            global amount 
            amount = int(entry.get()) 
            note2000 = amount // 2000
            amount % 2000
            note500 = amount // 500 
            amount % 500 
            note100 = amount // 100 
            amount % 100
            t1.delete(0 , END)
            t2.delete(0 , END)
            t3.delete(0 , END)
            t1.insert(END , str(note2000))
            t2.insert(END , str(note500)) 
            t3.insert(END , str(note100))
        except ValueError:
            messagebox.showerror('Error', ' Please enter a vaild amount') 
    btn = Button(top , text='Calculate', command=calculator,bg = 'blue', fg = 'white')  
    label.place(x=230 , y = 50) 
    entry.place(x=200 , y = 80) 
    btn.place(x=240 , y = 120)
    l1.place(x=180 , y=200) 
    l2.place(x=180 , y=230)
    l3.place(x=180 , y = 260) 
    t1.place(x = 270 , y = 200)
    t2.place(x = 270 , y =230) 
    t3.place(x=270 , y = 260) 
    top.mainloop()
root.mainloop()