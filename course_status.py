from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

# ================= DATABASE =================
def create_db():
    con = sqlite3.connect("rms.db")
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS student(
        sid INTEGER PRIMARY KEY,
        name TEXT,
        course TEXT,
        course_status TEXT DEFAULT 'Ongoing'
    )
    """)

    con.commit()
    con.close()


# ================= CLASS =================
class StudentCourseSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("Course Status")
        self.root.geometry("750x520")

        self.var_sid = StringVar()
        self.var_name = StringVar()
        self.var_course = StringVar()

        # ===== TITLE =====
        Label(root, text="Course Status System",
              font=("Arial", 18, "bold"),
              bg="blue", fg="white").pack(fill=X)

        # ===== FORM =====
        Label(root, text="Student ID").place(x=50, y=70)
        Entry(root, textvariable=self.var_sid).place(x=150, y=70)

        Label(root, text="Name").place(x=50, y=110)
        Entry(root, textvariable=self.var_name).place(x=150, y=110)

        Label(root, text="Course").place(x=50, y=150)
        Entry(root, textvariable=self.var_course).place(x=150, y=150)

        Button(root, text="Add Student", command=self.add_student,
               bg="green", fg="white").place(x=50, y=200, width=120)

        Button(root, text="Mark Completed", command=self.mark_completed,
               bg="orange").place(x=200, y=200, width=140)

        Button(root, text="Clear", command=self.clear).place(x=370, y=200, width=100)

        # ===== TABLE FRAME =====
        table_frame = Frame(self.root)
        table_frame.place(x=50, y=260, width=650, height=200)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(
            table_frame,
            columns=("sid", "name", "course", "status"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
            show="headings"
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("sid", text="ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("status", text="Status")

        self.student_table.pack(fill=BOTH, expand=1)

        self.fetch_data()

    # ===== ADD STUDENT =====
    def add_student(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()

        try:
            cur.execute("INSERT INTO student (sid,name,course) VALUES (?,?,?)",
                        (self.var_sid.get(), self.var_name.get(), self.var_course.get()))
            con.commit()
            messagebox.showinfo("Success", "Student Added")
            self.fetch_data()
            self.clear()
        except:
            messagebox.showerror("Error", "Student ID already exists")
        con.close()

    # ===== MARK COMPLETE =====
    def mark_completed(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()

        cur.execute("SELECT * FROM student WHERE sid=?", (self.var_sid.get(),))
        row = cur.fetchone()

        if row is None:
            messagebox.showerror("Error", "Student Not Found")
        else:
            cur.execute("UPDATE student SET course_status=? WHERE sid=?",
                        ("Completed", self.var_sid.get()))
            con.commit()
            messagebox.showinfo("Success", "Course Completed")

        con.close()
        self.fetch_data()

    # ===== FETCH =====
    def fetch_data(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()

        cur.execute("SELECT * FROM student")
        rows = cur.fetchall()

        self.student_table.delete(*self.student_table.get_children())

        for row in rows:
            if row[3] == "Completed":
                self.student_table.insert('', END, values=row, tags=("done",))
            else:
                self.student_table.insert('', END, values=row, tags=("pending",))

        self.student_table.tag_configure("done", foreground="green")
        self.student_table.tag_configure("pending", foreground="red")

        con.close()

    # ===== CLEAR =====
    def clear(self):
        self.var_sid.set("")
        self.var_name.set("")
        self.var_course.set("")


# ===== RUN =====
if __name__ == "__main__":
    create_db()
    root = Tk()
    obj = StudentCourseSystem(root)
    root.mainloop()