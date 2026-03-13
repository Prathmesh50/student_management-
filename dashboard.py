from tkinter import *
from PIL import Image, ImageTk
from course import CourseClass
from student import Student
from result import resultClass
from report import reportClass
from tkinter import messagebox
import sqlite3


class ProjectStudent:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        self.after_id = None

        # ===== Logo =====
        self.logo_dash = ImageTk.PhotoImage(file="images/logo_p.png")

        title = Label(
            self.root,
            text=" Student Result Management System ",
            padx=10,
            compound=LEFT,
            image=self.logo_dash,
            font=("goudy old style", 20, "bold"),
            bg="#033054",
            fg="white"
        )
        title.place(x=0, y=0, relwidth=1, height=50)

        # ===== Menu Frame =====
        M_Frame = LabelFrame(
            self.root,
            text="Menus",
            font=("times new roman", 15),
            bg="white"
        )
        M_Frame.place(x=10, y=70, width=1340, height=80)

        Button(
            M_Frame, text="Course",
            font=("goudy old style", 15, "bold"),
            bg="#0b5377", fg="white",
            cursor="hand2",
            command=self.add_course
        ).place(x=20, y=5, width=200, height=40)

        Button(
            M_Frame, text="Student",
            font=("goudy old style", 15, "bold"),
            bg="#0b5377", fg="white",
            cursor="hand2",
            command=self.add_student
        ).place(x=240, y=5, width=200, height=40)

        Button(
            M_Frame, text="Result",
            font=("goudy old style", 15, "bold"),
            bg="#0b5377", fg="white",
            cursor="hand2",
            command=self.add_result
        ).place(x=460, y=5, width=200, height=40)

        Button(
            M_Frame, text="View Result",
            font=("goudy old style", 15, "bold"),
            bg="#0b5377", fg="white",
            cursor="hand2",
            command=self.add_report
        ).place(x=680, y=5, width=200, height=40)

        Button(
            M_Frame, text="Logout",
            font=("goudy old style", 15, "bold"),
            bg="#0b5377", fg="white",
            cursor="hand2",
            command=self.logout
        ).place(x=900, y=5, width=200, height=40)

        Button(
            M_Frame, text="Exit",
            font=("goudy old style", 15, "bold"),
            bg="#0b5377", fg="white",
            cursor="hand2",
            command=self.exit_
        ).place(x=1120, y=5, width=200, height=40)

        # ===== Background Image =====
        self.bg_img = Image.open("images/bg.png")
        self.bg_img = self.bg_img.resize((920, 350), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)

        Label(self.root, image=self.bg_img).place(x=400, y=180, width=920, height=350)

        # ===== Dashboard Labels =====
        self.lbl_course = Label(
            self.root,
            text="Total Courses\n[0]",
            font=("goudy old style", 20),
            bd=10,
            relief=RIDGE,
            bg="#e43b06",
            fg="white"
        )
        self.lbl_course.place(x=400, y=530, width=300, height=90)

        self.lbl_student = Label(
            self.root,
            text="Total Students\n[0]",
            font=("goudy old style", 20),
            bd=10,
            relief=RIDGE,
            bg="#0676ad",
            fg="white"
        )
        self.lbl_student.place(x=710, y=530, width=300, height=90)

        self.lbl_result = Label(
            self.root,
            text="Total Results\n[0]",
            font=("goudy old style", 20),
            bd=10,
            relief=RIDGE,
            bg="#038074",
            fg="white"
        )
        self.lbl_result.place(x=1020, y=530, width=300, height=90)

        # ===== Footer =====
        footer = Label(
            self.root,
            text="SRMS - Student Result Management System\nContact us for any Technical Issue",
            font=("goudy old style", 12),
            bg="#262626",
            fg="white"
        )
        footer.pack(side=BOTTOM, fill=X)

        # Start updating dashboard
        self.update_details()

    # ===== Update Dashboard =====
    def update_details(self):
        try:
            con = sqlite3.connect("projectstudent.db")
            cur = con.cursor()

            cur.execute("SELECT * FROM course")
            course = cur.fetchall()
            self.lbl_course.config(text=f"Total Courses\n[{len(course)}]")

            cur.execute("SELECT * FROM student")
            student = cur.fetchall()
            self.lbl_student.config(text=f"Total Students\n[{len(student)}]")

            cur.execute("SELECT * FROM result")
            result = cur.fetchall()
            self.lbl_result.config(text=f"Total Results\n[{len(result)}]")

            con.close()

            # schedule next update
            self.after_id = self.root.after(2000, self.update_details)

        except:
            pass

    # ===== Menu Functions =====
    def add_course(self):
        new_win = Toplevel(self.root)
        CourseClass(new_win)

    def add_student(self):
        new_win = Toplevel(self.root)
        Student(new_win)

    def add_result(self):
        new_win = Toplevel(self.root)
        resultClass(new_win)

    def add_report(self):
        new_win = Toplevel(self.root)
        reportClass(new_win)

    # ===== Logout =====
    def logout(self):
        op = messagebox.askyesno("Confirm", "Do you really want to logout?", parent=self.root)
        if op:
            try:
                if self.after_id:
                    self.root.after_cancel(self.after_id)
            except:
                pass
            self.root.destroy()
            import login
            login.main()

    # ===== Exit =====
    def exit_(self):
        op = messagebox.askyesno("Confirm", "Do you really want to exit?", parent=self.root)
        if op:
            try:
                if self.after_id:
                    self.root.after_cancel(self.after_id)
            except:
                pass
            self.root.destroy()


# ===== Run =====
if __name__ == "__main__":
    root = Tk()
    obj = ProjectStudent(root)
    root.mainloop()