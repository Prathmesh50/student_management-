from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

class StudentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="white")

        title = Label(self.root, text=" Manage Student Details ",
                      font=("goudy old style", 20, "bold"),
                      bg="#033054", fg="white")
        title.place(x=10, y=15, width=1180, height=35)

        # Variables
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_course = StringVar()
        self.var_a_date = StringVar()
        self.var_state = StringVar()
        self.var_city = StringVar()
        self.var_pin = StringVar()

        # Left Fields
        Label(self.root, text="Roll No.").place(x=10, y=60)
        Label(self.root, text="Name").place(x=10, y=100)
        Label(self.root, text="Email").place(x=10, y=140)
        Label(self.root, text="Gender").place(x=10, y=180)

        Entry(self.root, textvariable=self.var_roll).place(x=150, y=60, width=200)
        Entry(self.root, textvariable=self.var_name).place(x=150, y=100, width=200)
        Entry(self.root, textvariable=self.var_email).place(x=150, y=140, width=200)

        self.txt_gender = ttk.Combobox(self.root, textvariable=self.var_gender,
                                      values=("Select", "Male", "Female", "Other"),
                                      state='readonly')
        self.txt_gender.place(x=150, y=180, width=200)
        self.txt_gender.current(0)

        # Right Fields
        Label(self.root, text="D.O.B").place(x=360, y=60)
        Label(self.root, text="Contact").place(x=360, y=100)
        Label(self.root, text="Admission").place(x=360, y=140)
        Label(self.root, text="Course").place(x=360, y=180)

        Entry(self.root, textvariable=self.var_dob).place(x=480, y=60, width=200)
        Entry(self.root, textvariable=self.var_contact).place(x=480, y=100, width=200)
        Entry(self.root, textvariable=self.var_a_date).place(x=480, y=140, width=200)
        Entry(self.root, textvariable=self.var_course).place(x=480, y=180, width=200)

        # Address
        Label(self.root, text="State").place(x=10, y=220)
        Entry(self.root, textvariable=self.var_state).place(x=150, y=220, width=150)

        Label(self.root, text="City").place(x=310, y=220)
        Entry(self.root, textvariable=self.var_city).place(x=380, y=220, width=100)

        Label(self.root, text="Pin").place(x=500, y=220)
        Entry(self.root, textvariable=self.var_pin).place(x=560, y=220, width=120)

        Label(self.root, text="Address").place(x=10, y=260)
        self.txt_address = Text(self.root)
        self.txt_address.place(x=150, y=260, width=540, height=100)

        # Buttons
        Button(self.root, text='Save', command=self.add, bg="blue", fg="white").place(x=150, y=400, width=100)
        Button(self.root, text='Update', command=self.update, bg="green", fg="white").place(x=270, y=400, width=100)
        Button(self.root, text='Delete', command=self.delete, bg="red", fg="white").place(x=390, y=400, width=100)
        Button(self.root, text='Clear', command=self.clear, bg="gray", fg="white").place(x=510, y=400, width=100)

        # Table
        table_frame = Frame(self.root, bd=2, relief=RIDGE)
        table_frame.place(x=720, y=100, width=470, height=300)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.CourseTable = ttk.Treeview(table_frame,
            columns=("roll","name","email","gender","dob","contact","admission","course","state","city","pin","address","status"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.CourseTable.xview)
        scroll_y.config(command=self.CourseTable.yview)

        for col in self.CourseTable["columns"]:
            self.CourseTable.heading(col, text=col)
            self.CourseTable.column(col, width=100)

        self.CourseTable["show"] = "headings"
        self.CourseTable.pack(fill=BOTH, expand=1)

        self.CourseTable.bind("<ButtonRelease-1>", self.get_data)

        self.create_table()
        self.show()

    def create_table(self):
        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS student(
        roll TEXT PRIMARY KEY,
        name TEXT,
        email TEXT,
        gender TEXT,
        dob TEXT,
        contact TEXT,
        admission TEXT,
        course TEXT,
        state TEXT,
        city TEXT,
        pin TEXT,
        address TEXT,
        course_status TEXT DEFAULT 'Ongoing'
        )
        """)
        con.commit()
        con.close()

    def add(self):
        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()
        try:
            cur.execute("insert into student values(?,?,?,?,?,?,?,?,?,?,?,?,?)",(
                self.var_roll.get(),
                self.var_name.get(),
                self.var_email.get(),
                self.var_gender.get(),
                self.var_dob.get(),
                self.var_contact.get(),
                self.var_a_date.get(),
                self.var_course.get(),
                self.var_state.get(),
                self.var_city.get(),
                self.var_pin.get(),
                self.txt_address.get("1.0",END),
                "Ongoing"
            ))
            con.commit()
            messagebox.showinfo("Success","Student Added")
            self.show()
        except Exception as e:
            messagebox.showerror("Error",str(e))
        con.close()

    def update(self):
        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()
        cur.execute("""update student set 
        name=?,email=?,gender=?,dob=?,contact=?,admission=?,course=?,state=?,city=?,pin=?,address=? 
        where roll=?""",(
            self.var_name.get(),
            self.var_email.get(),
            self.var_gender.get(),
            self.var_dob.get(),
            self.var_contact.get(),
            self.var_a_date.get(),
            self.var_course.get(),
            self.var_state.get(),
            self.var_city.get(),
            self.var_pin.get(),
            self.txt_address.get("1.0",END),
            self.var_roll.get()
        ))
        con.commit()
        messagebox.showinfo("Success","Updated")
        self.show()
        con.close()

    def delete(self):
        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()
        cur.execute("delete from student where roll=?",(self.var_roll.get(),))
        con.commit()
        messagebox.showinfo("Deleted","Student Deleted")
        self.show()
        con.close()

    def clear(self):
        self.var_roll.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_dob.set("")
        self.var_contact.set("")
        self.var_a_date.set("")
        self.var_course.set("")
        self.var_state.set("")
        self.var_city.set("")
        self.var_pin.set("")
        self.txt_address.delete("1.0",END)

    def get_data(self,ev):
        row = self.CourseTable.item(self.CourseTable.focus())["values"]
        self.var_roll.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_dob.set(row[4])
        self.var_contact.set(row[5])
        self.var_a_date.set(row[6])
        self.var_course.set(row[7])
        self.var_state.set(row[8])
        self.var_city.set(row[9])
        self.var_pin.set(row[10])
        self.txt_address.delete("1.0",END)
        self.txt_address.insert(END,row[11])

    def show(self):
        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()
        cur.execute("select * from student")
        rows = cur.fetchall()
        self.CourseTable.delete(*self.CourseTable.get_children())
        for r in rows:
            self.CourseTable.insert('',END,values=r)
        con.close()


if __name__=="__main__":
    root = Tk()
    obj = StudentClass(root)
    root.mainloop()