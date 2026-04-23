from tkinter import *
from PIL import Image, ImageTk
from course import CourseClass
from student import StudentClass
from test import TestClass
from view_test import ViewTestClass
from attendance import AttendanceClass
from view_attendance import ViewAttendanceClass
from course_status import StudentCourseSystem
from result import ResultClass
from tkinter import messagebox


class ProjectStudent:

    def __init__(self, root, login_obj):
        self.root = root
        self.login_obj = login_obj

        self.root.title("Student Management Dashboard")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        title = Label(self.root, text="Student Management Dashboard",
                      font=("goudy old style", 30, "bold"),
                      bg="#033054", fg="white")
        title.pack(fill=X)

        # Background
        width = self.root.winfo_screenwidth()
        height = self.root.winfo_screenheight()

        try:
            img = Image.open("image/bg2.png")
            img = img.resize((width, height), Image.LANCZOS)
            self.bg = ImageTk.PhotoImage(img)
            Label(self.root, image=self.bg).place(x=0, y=0, relwidth=1, relheight=1)
        except:
            self.root.config(bg="lightgrey")

        # Buttons
        Button(self.root, text="Course", command=self.add_course,
               font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white").place(x=50, y=120, width=180, height=40)

        Button(self.root, text="Student", command=self.add_student,
               font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white").place(x=250, y=120, width=180, height=40)

        Button(self.root, text="Test", command=self.add_test,
               font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white").place(x=450, y=120, width=180, height=40)

        Button(self.root, text="View Test", command=self.view_test,
               font=("goudy old style", 15, "bold"),
               bg="#e67e22", fg="white").place(x=650, y=120, width=180, height=40)

        Button(self.root, text="Attendance", command=self.add_attendance,
               font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white").place(x=250, y=200, width=180, height=40)

        Button(self.root, text="View Attendance", command=self.view_attendance,
               font=("goudy old style", 15, "bold"),
               bg="#e67e22", fg="white").place(x=450, y=200, width=180, height=40)

        Button(self.root, text="Result", command=self.add_result,
               font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white").place(x=350, y=280, width=180, height=40)

        Button(self.root, text="Logout", command=self.logout,
               font=("goudy old style", 15, "bold"),
               bg="orange", fg="white").place(x=50, y=400, width=120, height=40)

        Button(self.root, text="Exit", command=self.exit_app,
               font=("goudy old style", 15, "bold"),
               bg="red", fg="white").place(x=650, y=400, width=120, height=40)
        
        btn_course_status = Button(self.root, text="Course Status",
                          command=self.course_status,
                          font=("goudy old style", 15, "bold"),
                          bg="#6a0dad", fg="white",
                          cursor="hand2")

        btn_course_status.place(x=350, y=350, width=180, height=40)

    # Functions
    def add_course(self):
        new = Toplevel(self.root)
        CourseClass(new)

    def add_student(self):
        new = Toplevel(self.root)
        StudentClass(new)

    def add_test(self):
        new = Toplevel(self.root)
        TestClass(new)

    def view_test(self):
        new = Toplevel(self.root)
        ViewTestClass(new)

    def add_attendance(self):
        new = Toplevel(self.root)
        AttendanceClass(new)

    def view_attendance(self):
        new = Toplevel(self.root)
        ViewAttendanceClass(new)

    def add_result(self):
        new = Toplevel(self.root)
        ResultClass(new)

    # ✅ Logout with clear fields
    def logout(self):
        op = messagebox.askyesno("Logout", "Do you really want to logout?")
        if op:
            self.root.destroy()
            self.login_obj.clear_fields()
            self.login_obj.root.deiconify()

    # ✅ Exit app
    def exit_app(self):
        op = messagebox.askyesno("Confirm Exit", "Do you really want to exit?")
        if op:
            self.root.quit()
            self.root.destroy()

    def course_status(self):
        new_win = Toplevel(self.root)   # create new window
        self.new_obj = StudentCourseSystem(new_win)