# tkinter
import tkinter as tk 
from tkinter import messagebox
# window creation
root = tk.Tk()
# increase window size
root.geometry("450x600")
# change title
root.title("Student registration form")
# widgets 1.labels
tk.Label(
     root,font=(21),text="Name ").grid(row=0,column=0,padx=10,pady=10)
# 2.entry
name = tk.Entry(root)
name.grid(row=0,column=1)
# age 
tk.Label(root,font=(21),text="Age").grid(row=1,column=0,padx=10,pady=10)
age = tk.Entry(root)
age.grid(row=1,column=1)
# email 
tk.Label(root,font=(21),text="email").grid(row=2,column=0,padx=10,pady=10)
email = tk.Entry(root)
email.grid(row=2,column=1)
tk.Label(root,font=21,text="Money").grid(row=3,column=0)
money = tk.Spinbox(
     root,
     from_=0,
     to=5000
)
money.grid(row=3,column=1,columnspan=4)
tk.Label(root,font=21,text="Year").grid(row=4,column=0)
year = tk.Scale(root,from_=0,to=4,orient=tk.HORIZONTAL)
year.grid(row=4,column=1)

def display():
     student_name=name.get()
     student_age =age.get()
     student_email = email.get()
     if student_name == "":
          messagebox.showwarning("Warning","Please enter you name")
     elif student_age == "":
          messagebox.showwarning("Warning","enter age")
     elif student_email == "":
          messagebox.showerror("Warning","Please your email")
     else:
          messagebox.showinfo("Data","Register successfully")
     print(f"Name: {student_name}\n Age: {age.get()}\n Email: {email.get()} \n Money: {money.get()} and studing year {year.get()}")
# mouse events
def mouseEvent(event):
      print("Mouse occur",event)
# to call mouse events
root.bind("<Button-2>",mouseEvent)
# buttons
tk.Button(root,text="submit",font=21,command=display).grid(row=5 ,column=1,columnspan=2)
# icon change
root.iconbitmap("workspace3_122057.ico")
# bg change
# root.config(bg="grey")
# application running
root.mainloop()