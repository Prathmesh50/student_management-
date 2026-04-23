from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import pymysql


class Login_window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.state("zoomed")
        self.root.geometry("1350x700+0+0")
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
        login_frame.place(x=500, y=200, width=400, height=450)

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
               bg="#B00857", fg="white").place(x=40, y=280, width=140)

        # Register Button
        Button(login_frame, text="Register",
               command=self.open_register,
               font=("times new roman", 14, "bold"),
               bg="green", fg="white").place(x=200, y=280, width=160)

        # Forgot Password
        Button(login_frame, text="Forgot Password?",
               command=self.forgot_password,
               font=("times new roman", 12, "bold"),
               bg="#04111c", fg="#00d4ff", bd=0).place(x=120, y=340)

    # ================= LOGIN =================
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

                # ✅ OPEN DASHBOARD (FIXED)
                self.root.withdraw()
                import dashboard
                self.new_win = Toplevel(self.root)
                dashboard.ProjectStudent(self.new_win, self)

            con.close()

        except Exception as es:
            messagebox.showerror("Error", str(es), parent=self.root)

    # ================= REGISTER =================
    def open_register(self):
        try:
            import register
            self.new_win = Toplevel(self.root)
            register.Register(self.new_win)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= FORGOT PASSWORD =================
    def forgot_password(self):
        if self.txt_email.get() == "":
            messagebox.showerror("Error", "Enter Email First", parent=self.root)
            return

        self.win = Toplevel(self.root)
        self.win.title("Reset Password")
        self.win.geometry("400x350+500+200")

        Label(self.win, text="Reset Password",
              font=("times new roman", 20, "bold")).pack(pady=20)

        Label(self.win, text="Security Question").pack()
        self.cmb_quest = ttk.Combobox(self.win, state='readonly')
        self.cmb_quest['values'] = ("Select", "Your First Pet Name",
                                   "Your Birth Place", "Your Best Friend Name")
        self.cmb_quest.current(0)
        self.cmb_quest.pack(pady=5)

        Label(self.win, text="Answer").pack()
        self.txt_answer = Entry(self.win)
        self.txt_answer.pack(pady=5)

        Label(self.win, text="New Password").pack()
        self.txt_newpass = Entry(self.win, show="*")
        self.txt_newpass.pack(pady=5)

        Button(self.win, text="Reset", bg="green", fg="white",
               command=self.reset_password).pack(pady=20)

    def reset_password(self):
        try:
            con = pymysql.connect(host="localhost", user="root", password="", database="employee")
            cur = con.cursor()

            cur.execute("SELECT * FROM employee WHERE email=%s AND question=%s AND answer=%s",
                        (self.txt_email.get(), self.cmb_quest.get(), self.txt_answer.get()))

            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Error", "Invalid Details", parent=self.win)
            else:
                cur.execute("UPDATE employee SET password=%s WHERE email=%s",
                            (self.txt_newpass.get(), self.txt_email.get()))
                con.commit()
                messagebox.showinfo("Success", "Password Reset Successful", parent=self.win)
                self.win.destroy()

            con.close()

        except Exception as es:
            messagebox.showerror("Error", str(es), parent=self.win)

    # ================= CLEAR =================
    def clear_fields(self):
        self.txt_email.delete(0, END)
        self.txt_pass.delete(0, END)


# ================= MAIN =================
if __name__ == "__main__":
    root = Tk()
    obj = Login_window(root)
    root.mainloop()