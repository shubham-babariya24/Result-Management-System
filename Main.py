import sqlite3
from tkinter import *

# database
conn = sqlite3.connect("result.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS student(roll INTEGER, name TEXT, marks INTEGER)")
conn.commit()

# add data
def add():
    r = roll.get()
    n = name.get()
    m = marks.get()
    
    cur.execute("INSERT INTO student VALUES(?,?,?)",(r,n,m))
    conn.commit()
    show()

# show data
def show():
    listbox.delete(0,END)
    cur.execute("SELECT * FROM student")
    rows = cur.fetchall()
    
    for row in rows:
        listbox.insert(END,row)

# GUI
root = Tk()
root.title("Result Management System")
root.geometry("400x400")

Label(root,text="Roll No").pack()
roll = Entry(root)
roll.pack()

Label(root,text="Name").pack()
name = Entry(root)
name.pack()

Label(root,text="Marks").pack()
marks = Entry(root)
marks.pack()

Button(root,text="Add Result",command=add).pack(pady=10)
Button(root,text="Show Result",command=show).pack()

listbox = Listbox(root,width=50)
listbox.pack(pady=20)

root.mainloop()

