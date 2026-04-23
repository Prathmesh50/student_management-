from tkinter import *
from tkinter import ttk, messagebox
from view_result import ViewResultClass
import sqlite3

class ResultClass:

    def __init__(self, root):

        self.root = root
        self.root.title("Result Module")
        self.root.geometry("700x500+350+150")
        self.root.config(bg="white")

        title = Label(self.root, text="Student Result",
                      font=("goudy old style", 25, "bold"),
                      bg="#033054", fg="white")
        title.pack(fill=X)

        # Student
        Label(self.root, text="Student Name",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=80)

        self.txt_student = Entry(self.root, font=("goudy old style", 15))
        self.txt_student.place(x=220, y=80, width=200)

        # Course
        Label(self.root, text="Course",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=140)

        self.txt_course = Entry(self.root, font=("goudy old style", 15))
        self.txt_course.place(x=220, y=140, width=200)

        # Test Name
        Label(self.root, text="Test Name",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=200)

        self.txt_test = Entry(self.root, font=("goudy old style", 15))
        self.txt_test.place(x=220, y=200, width=200)

        # Marks
        Label(self.root, text="Marks",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=260)

        self.txt_marks = Entry(self.root, font=("goudy old style", 15))
        self.txt_marks.place(x=220, y=260, width=200)

        # Buttons
        Button(self.root, text="Calculate",
               command=self.calculate,
               font=("goudy old style", 15, "bold"),
               bg="green", fg="white").place(x=100, y=330, width=120)

        Button(self.root, text="Save Result",
               command=self.save,
               font=("goudy old style", 15, "bold"),
               bg="blue", fg="white").place(x=250, y=330, width=150)

        Button(self.root, text="View Result",
               command=self.view_result,
               font=("goudy old style", 15, "bold"),
               bg="orange", fg="white").place(x=430, y=330, width=150)

        self.lbl_result = Label(self.root, text="",
                                font=("goudy old style", 18, "bold"),
                                bg="white", fg="blue")
        self.lbl_result.place(x=220, y=400)

    # ==============================
    # Calculate Result
    # ==============================
    def calculate(self):
        try:
            marks = int(self.txt_marks.get())

            if marks >= 40:
                result = "PASS"
            else:
                result = "FAIL"

            self.lbl_result.config(
                text=f"Marks: {marks}   Result: {result}"
            )

        except:
            messagebox.showerror("Error", "Enter valid numeric marks")

    # ==============================
    # Save Result
    # ==============================
    def save(self):

        try:
            # Validation
            if self.txt_student.get() == "" or self.txt_course.get() == "" or \
               self.txt_test.get() == "" or self.txt_marks.get() == "":
                messagebox.showerror("Error", "All fields are required")
                return

            # Database connection
            con = sqlite3.connect("projectStudent.db")
            cur = con.cursor()

            # Create result table if not exists
            cur.execute("""
            CREATE TABLE IF NOT EXISTS result(
                student TEXT,
                course TEXT,
                test TEXT,
                marks INTEGER,
                result TEXT
            )
            """)

            # Optional check (remove if not needed)
            cur.execute("SELECT * FROM student WHERE name=? AND course=?",
                        (self.txt_student.get(), self.txt_course.get()))
            student_row = cur.fetchone()

            if student_row is None:
                messagebox.showerror("Error", "Student not found in database")
                return

            cur.execute("SELECT * FROM test WHERE name=?",
                        (self.txt_test.get(),))
            test_row = cur.fetchone()

            if test_row is None:
                messagebox.showerror("Error", "Test not found in database")
                return

            # Marks
            marks = int(self.txt_marks.get())
            res = "PASS" if marks >= 40 else "FAIL"

            # Insert data
            cur.execute("INSERT INTO result VALUES(?,?,?,?,?)",
                        (self.txt_student.get(),
                         self.txt_course.get(),
                         self.txt_test.get(),
                         marks,
                         res))

            con.commit()

            messagebox.showinfo("Success", "Result Saved Successfully")

            # Clear fields after save
            self.clear()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}")

        finally:
            con.close()

    # ==============================
    # Clear Fields
    # ==============================
    def clear(self):
        self.txt_student.delete(0, END)
        self.txt_course.delete(0, END)
        self.txt_test.delete(0, END)
        self.txt_marks.delete(0, END)
        self.lbl_result.config(text="")

    # ==============================
    # View Result Window
    # ==============================
    def view_result(self):
        new = Toplevel(self.root)
        ViewResultClass(new)