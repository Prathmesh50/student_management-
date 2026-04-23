from tkinter import *
from tkinter import ttk
import sqlite3

class ViewTestClass:

    def __init__(self,root):

        self.root=root
        self.root.title("View Test")
        self.root.geometry("1200x480+80+170")

        self.table=ttk.Treeview(self.root,
            columns=("course","test","students"),
            show="headings")

        self.table.heading("course",text="Course")
        self.table.heading("test",text="Test")
        self.table.heading("students",text="Students")

        self.table.pack(fill=BOTH,expand=1)

        self.fetch()

    def fetch(self):

        con=sqlite3.connect("projectstudent.db")
        cur=con.cursor()

        cur.execute("SELECT * FROM test")
        rows=cur.fetchall()

        for row in rows:
            self.table.insert("",END,values=row)

        con.close()