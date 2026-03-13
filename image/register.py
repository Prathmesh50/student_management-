from tkinter import *
from tkinter import ttk,messagebox
from PIL import Image,ImageTk
import pymysql

class Register:
    def __init__(self,root):
        self.root=root
        self.root.title("Register")
        self.root.geometry("1350x700+0+0")

        self.bg=ImageTk.PhotoImage(file="images/b2.jpg")
        Label(self.root,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)

        frame=Frame(self.root,bg="white")
        frame.place(x=400,y=120,width=550,height=500)

        Label(frame,text="REGISTER HERE",
              font=("times new roman",30,"bold"),
              bg="white",fg="green").place(x=120,y=30)

        Label(frame,text="First Name",font=("times new roman",15)).place(x=50,y=120)
        self.txt_fname=Entry(frame,font=("times new roman",15))
        self.txt_fname.place(x=50,y=150,width=200)

        Label(frame,text="Last Name",font=("times new roman",15)).place(x=300,y=120)
        self.txt_lname=Entry(frame,font=("times new roman",15))
        self.txt_lname.place(x=300,y=150,width=200)

        Label(frame,text="Contact",font=("times new roman",15)).place(x=50,y=200)
        self.txt_contact=Entry(frame,font=("times new roman",15))
        self.txt_contact.place(x=50,y=230,width=200)

        Label(frame,text="Email",font=("times new roman",15)).place(x=300,y=200)
        self.txt_email=Entry(frame,font=("times new roman",15))
        self.txt_email.place(x=300,y=230,width=200)

        Label(frame,text="Password",font=("times new roman",15)).place(x=50,y=280)
        self.txt_pass=Entry(frame,font=("times new roman",15),show="*")
        self.txt_pass.place(x=50,y=310,width=200)

        Label(frame,text="Confirm Password",font=("times new roman",15)).place(x=300,y=280)
        self.txt_cpass=Entry(frame,font=("times new roman",15),show="*")
        self.txt_cpass.place(x=300,y=310,width=200)

        Button(frame,text="Register",
               command=self.register_data,
               bg="green",fg="white",
               font=("times new roman",18)).place(x=180,y=380)

        Button(frame,text="Login",
               command=self.login_window,
               bg="blue",fg="white",
               font=("times new roman",18)).place(x=320,y=380)

    def login_window(self):
        self.root.destroy()
        import login
        login.main()

    def register_data(self):

        if self.txt_email.get()=="":
            messagebox.showerror("Error","All fields required",parent=self.root)
            return

        if self.txt_pass.get()!=self.txt_cpass.get():
            messagebox.showerror("Error","Passwords do not match",parent=self.root)
            return

        try:
            con=pymysql.connect(host="localhost",user="root",password="",database="employee")
            cur=con.cursor()

            cur.execute("insert into employee(f_name,l_name,contact,email,password) values(%s,%s,%s,%s,%s)",
                        (
                            self.txt_fname.get(),
                            self.txt_lname.get(),
                            self.txt_contact.get(),
                            self.txt_email.get(),
                            self.txt_pass.get()
                        ))

            con.commit()
            con.close()

            messagebox.showinfo("Success","Registration Successful",parent=self.root)

        except Exception as es:
            messagebox.showerror("Error",f"{str(es)}",parent=self.root)


def main():
    root=Tk()
    obj=Register(root)
    root.mainloop()

if __name__=="__main__":
    main()