from tkinter import *
from tkinter import messagebox
import sqlite3

class TestClass:

    def __init__(self,root):

        self.root = root
        self.root.title("Test Management")
        self.root.geometry("600x450+350+150")
        self.root.config(bg="white")

        title = Label(self.root,
                      text="Test Management",
                      font=("goudy old style",30,"bold"),
                      bg="#033054",
                      fg="white")
        title.pack(fill=X)

        Label(self.root,text="Course",
            font=("goudy old style",18),
            bg="white").place(x=80,y=120)

        Label(self.root,text="Test Name",
            font=("goudy old style",18),
            bg="white").place(x=80,y=200)

        Label(self.root,text="Students",
            font=("goudy old style",18),
            bg="white").place(x=80,y=280)
        
        self.txt_course = Entry(self.root,font=("goudy old style",18))
        self.txt_course.place(x=250,y=120,width=250,height=35)

        self.txt_test = Entry(self.root,font=("goudy old style",18))
        self.txt_test.place(x=250,y=200,width=250,height=35)

        self.txt_students = Entry(self.root,font=("goudy old style",18))
        self.txt_students.place(x=250,y=280,width=250,height=35)

        Button(self.root,text="Save",
            command=self.save,
            font=("goudy old style",18,"bold"),
            bg="green",fg="white").place(x=100,y=350,width=120,height=45)

        Button(self.root,text="Update",
            command=self.update,
            font=("goudy old style",18,"bold"),
            bg="blue",fg="white").place(x=250,y=350,width=120,height=45)

        Button(self.root,text="Delete",
            command=self.delete,
            font=("goudy old style",18,"bold"),
            bg="red",fg="white").place(x=400,y=350,width=120,height=45)

    def save(self):

        if self.txt_course.get()=="" or self.txt_test.get()=="":
            messagebox.showerror("Error","All fields required")
            return

        con=sqlite3.connect("projectStudent.db")
        cur=con.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS test(
        course TEXT,
        test_name TEXT,
        students INTEGER
        )
        """)

        cur.execute("INSERT INTO test VALUES(?,?,?)",
                    (self.txt_course.get(),
                    self.txt_test.get(),
                    self.txt_students.get()))

        con.commit()
        con.close()

        messagebox.showinfo("Success","Test Added")

    def update(self):

        con=sqlite3.connect("projectStudent.db")
        cur=con.cursor()

        cur.execute("UPDATE test SET course=?,students=? WHERE test_name=?",
                    (self.txt_course.get(),
                     self.txt_students.get(),
                     self.txt_test.get()))

        con.commit()
        con.close()

        messagebox.showinfo("Updated","Test Updated")

    def delete(self):

        con=sqlite3.connect("projectStudent.db")
        cur=con.cursor()

        cur.execute("DELETE FROM test WHERE test_name=?",
                    (self.txt_test.get(),))

        con.commit()
        con.close()

        messagebox.showinfo("Deleted","Test Deleted")