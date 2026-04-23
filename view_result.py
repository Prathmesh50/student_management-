from tkinter import *
from tkinter import ttk
import sqlite3

class ViewResultClass:

    def __init__(self,root):

        self.root=root
        self.root.title("View Result")
        self.root.geometry("700x400+350+200")
        self.root.config(bg="white")

        title=Label(self.root,text="All Student Results",
                    font=("goudy old style",20,"bold"),
                    bg="#033054",fg="white")
        title.pack(fill=X)

        # Table
        self.table=ttk.Treeview(self.root,
                columns=("student","course","sem","marks","result"),
                show="headings")

        self.table.heading("student",text="Student")
        self.table.heading("course",text="Course")
        self.table.heading("sem",text="Semester")
        self.table.heading("marks",text="Marks")
        self.table.heading("result",text="Result")

        self.table.pack(fill=BOTH,expand=1)

        # Load data
        self.fetch_data()


    def fetch_data(self):

        con=sqlite3.connect("projectstudent.db")
        cur=con.cursor()

        cur.execute("SELECT student,course,sem,marks,result FROM result")

        rows=cur.fetchall()

        # Clear table
        self.table.delete(*self.table.get_children())

        for row in rows:
            self.table.insert("",END,values=row)

        con.close()