from tkinter import *
from PIL import Image, ImageTk
import pymysql
from tkinter import messagebox


class Login_window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.state("zoomed")
        self.root.config(bg="white")

        width = self.root.winfo_screenwidth()
        height = self.root.winfo_screenheight()

        # Background Image
        try:
            self.bg_img = Image.open("images/backg.jpg")
            self.bg_img = self.bg_img.resize((width, height), Image.LANCZOS)
            self.bg = ImageTk.PhotoImage(self.bg_img)
            Label(self.root, image=self.bg).place(x=0, y=0, relwidth=1, relheight=1)
        except:
            self.root.config(bg="lightblue")

        # Login Frame
        login_frame = Frame(self.root, bg="#04111c")
        login_frame.place(x=500, y=200, width=400, height=400)

        Label(login_frame, text="LOGIN HERE",
              font=("times new roman", 30, "bold"),
              bg="#04111c", fg="#00d4ff").place(x=80, y=30)

        # Email
        Label(login_frame, text="Email",
              font=("times new roman", 18, "bold"),
              bg="#04111c", fg="white").place(x=40, y=120)

        self.txt_email = Entry(login_frame, font=("times new roman", 15))
        self.txt_email.place(x=40, y=150, width=320)

        # Password
        Label(login_frame, text="Password",
              font=("times new roman", 18, "bold"),
              bg="#04111c", fg="white").place(x=40, y=200)

        self.txt_pass = Entry(login_frame, font=("times new roman", 15), show="*")
        self.txt_pass.place(x=40, y=230, width=320)

        # Login Button
        Button(login_frame, text="Login",
               command=self.login,
               font=("times new roman", 18, "bold"),
               bg="#B00857", fg="white").place(x=40, y=300, width=140)

        # Register Button
        Button(login_frame, text="Register",
               command=self.register_window,
               font=("times new roman", 18, "bold"),
               bg="#08A3D2", fg="white").place(x=220, y=300, width=140)

        # Forgot Password
        Button(login_frame, text="Forgot Password?",
               command=self.forget_password_window,
               font=("times new roman", 12, "underline"),
               bg="#04111c", fg="#00d4ff",
               bd=0).place(x=230, y=350)

    # Register Page
    def register_window(self):
        self.root.destroy()
        import register
        register.main()

    # Login Function
    def login(self):

        if self.txt_email.get() == "" or self.txt_pass.get() == "":
            messagebox.showerror("Error", "All fields required", parent=self.root)
            return

        try:
            con = pymysql.connect(host="localhost", user="root", password="", database="employee")
            cur = con.cursor()

            cur.execute("SELECT * FROM employee WHERE email=%s AND password=%s",
                        (self.txt_email.get(), self.txt_pass.get()))

            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Error", "Invalid Email or Password", parent=self.root)

            else:
                messagebox.showinfo("Success", "Login Successful", parent=self.root)

                self.root.destroy()

                import dashboard
                root = Tk()
                dashboard.ProjectStudent(root)
                root.mainloop()

            con.close()

        except Exception as es:
            messagebox.showerror("Error", f"{str(es)}", parent=self.root)

    # Forgot Password Window
    def forget_password_window(self):

        if self.txt_email.get() == "":
            messagebox.showerror("Error", "Enter Email First", parent=self.root)
            return

        try:
            con = pymysql.connect(host="localhost", user="root", password="", database="employee")
            cur = con.cursor()

            cur.execute("SELECT question FROM employee WHERE email=%s",
                        (self.txt_email.get(),))

            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Error", "Invalid Email Address", parent=self.root)
                return

            con.close()

            self.root2 = Toplevel(self.root)
            self.root2.title("Reset Password")
            self.root2.geometry("350x450+500+200")
            self.root2.config(bg="white")

            self.root2.focus_force()
            self.root2.grab_set()

            Label(self.root2, text="Reset Password",
                  font=("times new roman", 20, "bold"),
                  bg="white", fg="red").pack(pady=15)

            Label(self.root2, text="Security Question",
                  font=("times new roman", 15),
                  bg="white").pack(pady=10)

            self.lbl_question = Label(self.root2,
                                      text=row[0],
                                      font=("times new roman", 14),
                                      bg="lightgrey",
                                      width=25)
            self.lbl_question.pack(pady=10)

            Label(self.root2, text="Answer",
                  font=("times new roman", 15),
                  bg="white").pack(pady=10)

            self.txt_answer = Entry(self.root2, font=("times new roman", 15))
            self.txt_answer.pack(pady=10)

            Label(self.root2, text="New Password",
                  font=("times new roman", 15),
                  bg="white").pack(pady=10)

            self.txt_new_pass = Entry(self.root2, font=("times new roman", 15))
            self.txt_new_pass.pack(pady=10)

            Button(self.root2, text="Reset",
                   command=self.reset_password,
                   bg="green", fg="white",
                   font=("times new roman", 15, "bold")).pack(pady=30)

        except Exception as es:
            messagebox.showerror("Error", str(es), parent=self.root)

    # Reset Password
    def reset_password(self):

        if self.txt_answer.get() == "" or self.txt_new_pass.get() == "":
            messagebox.showerror("Error", "All fields required", parent=self.root2)
            return

        try:
            con = pymysql.connect(host="localhost", user="root", password="", database="employee")
            cur = con.cursor()

            cur.execute("SELECT * FROM employee WHERE email=%s AND answer=%s",
                        (self.txt_email.get(), self.txt_answer.get()))

            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Error", "Incorrect Answer", parent=self.root2)

            else:
                cur.execute("UPDATE employee SET password=%s WHERE email=%s",
                            (self.txt_new_pass.get(), self.txt_email.get()))

                con.commit()

                messagebox.showinfo("Success", "Password Reset Successfully", parent=self.root2)
                self.root2.destroy()

            con.close()

        except Exception as es:
            messagebox.showerror("Error", str(es), parent=self.root2)


def main():
    root = Tk()
    obj = Login_window(root)
    root.mainloop()


if __name__ == "__main__":
    main()