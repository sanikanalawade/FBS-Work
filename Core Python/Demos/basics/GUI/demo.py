import tkinter as tk
root=tk.Tk()
root.title("This is my app")
root.geometry("400x500")
# l1=tk.Label(root,text='Left',font=("Goudy stout",20),bg='pink',fg='gray')
# l2=tk.Label(root,text='Right',font=("Goudy stout",20),bg='orange',fg='yellow')
# l3=tk.Label(root,text='Top',font=("Goudy stout",20),bg='blue',fg='black')
# l4=tk.Label(root,text='Bottom',font=("Goudy stout",20),bg='blue',fg='black')

# l1.pack(side='left') # layout manager
# l2.pack(side='right')
# l3.pack(side='top')
# l4.pack(side='bottom')
# l1.grid(row=1,column=1)
# l2.grid(row=2,column=2)
e=tk.Entry(root)
e.pack()
def show():
    print(e.get())
btn=tk.Button(root,text="Submit",command=show, bg='blue',fg='White') #Command is used to action the sumbit button
btn.pack()
root.mainloop() # mainloop hold the screen