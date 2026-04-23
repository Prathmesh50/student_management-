from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

class AttendanceClass:

    def __init__(self, root):

        self.root = root
        self.root.title("Attendance")
        self.root.geometry("1200x480+80+170")

        # ===== Labels =====
        Label(self.root, text="Course",
              font=("goudy old style", 18)).place(x=80, y=80)

        Label(self.root, text="Student ID",
              font=("goudy old style", 18)).place(x=80, y=150)

        Label(self.root, text="Date",
              font=("goudy old style", 18)).place(x=80, y=210)

        Label(self.root, text="Status",
              font=("goudy old style", 18)).place(x=80, y=270)

        # ===== Entry Fields =====
        self.txt_course = Entry(self.root, font=("goudy old style", 18))
        self.txt_course.place(x=250, y=80, width=250, height=35)

        self.txt_student = Entry(self.root, font=("goudy old style", 18))
        self.txt_student.place(x=250, y=150, width=250, height=35)

        self.txt_date = Entry(self.root, font=("goudy old style", 18))
        self.txt_date.place(x=250, y=210, width=250, height=35)

        # ===== Combobox =====
        self.status = ttk.Combobox(self.root,
                                  values=("Present", "Absent"),
                                  font=("goudy old style", 18),
                                  state="readonly")
        self.status.place(x=250, y=270, width=250, height=35)

        # ===== Buttons =====
        Button(self.root, text="Save",
               command=self.save_attendance,
               font=("goudy old style", 18, "bold"),
               bg="green", fg="white").place(x=250, y=350, width=120, height=40)

        Button(self.root, text="Clear",
               command=self.clear,
               font=("goudy old style", 18, "bold"),
               bg="gray", fg="white").place(x=400, y=350, width=120, height=40)

        # ✅ Create attendance table if not exists
        self.create_attendance_table()

    # ================= CREATE TABLE =================
    def create_attendance_table(self):
        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS attendance(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll TEXT,
            course TEXT,
            date TEXT,
            status TEXT
        )
        """)

        con.commit()
        con.close()

    # ================= SAVE ATTENDANCE =================
    def save_attendance(self):

        roll = self.txt_student.get()
        course = self.txt_course.get()
        date = self.txt_date.get()
        status = self.status.get()

        # ===== Validation =====
        if roll == "" or course == "" or date == "" or status == "":
            messagebox.showerror("Error", "All fields are required")
            return

        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()

        try:
            # ✅ Check student exists
            cur.execute("SELECT course_status FROM student WHERE roll=?", (roll,))
            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Error", "Student not found")
                return

            # ✅ Block if course completed
            if row[0] == "Completed":
                messagebox.showerror("Error", "Course already completed! Attendance not allowed.")
                return

            # ✅ Insert attendance (using roll column)
            cur.execute("""
                INSERT INTO attendance (roll, course, date, status)
                VALUES (?, ?, ?, ?)
            """, (roll, course, date, status))

            con.commit()
            messagebox.showinfo("Success", "Attendance Saved Successfully")

            self.clear()

        except Exception as e:
            messagebox.showerror("Error", str(e))

        finally:
            con.close()

    # ================= CLEAR =================
    def clear(self):
        self.txt_student.delete(0, END)
        self.txt_course.delete(0, END)
        self.txt_date.delete(0, END)
        self.status.set("")


# ================= RUN =================
if __name__ == "__main__":
    root = Tk()
    obj = AttendanceClass(root)
    root.mainloop()