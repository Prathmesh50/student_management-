from tkinter import *
from tkinter import ttk,messagebox
from PIL import Image,ImageTk
import pymysql
import os

class Register:
    def __init__(self,root):
        self.root=root
        self.root.title("Regiseration Window")
        self.root.geometry("1350x700+0+0")

        # FULL SCREEN
        self.root.state("zoomed")
     
        # Screen size
        width=self.root.winfo_screenwidth()
        height=self.root.winfo_screenheight()

        # Background Image
        self.bg_img=Image.open("image/b2.jpg")
        self.bg_img=self.bg_img.resize((width,height),Image.LANCZOS)
        self.bg=ImageTk.PhotoImage(self.bg_img)

        self.bg_label=Label(self.root,image=self.bg)
        self.bg_label.place(x=0,y=0,relwidth=1,relheight=1)

        frame=Frame(self.root,bg="white")
        frame.place(x=800, y=80, width=900, height=600)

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

        Label(frame,text="Security Question",font=("times new roman",15)).place(x=50,y=270)

        self.cmb_quest=ttk.Combobox(frame,font=("times new roman",13),state='readonly',justify=CENTER)
        self.cmb_quest['values']=("Select","Your First Pet Name","Your Birth Place","Your Best Friend Name")
        self.cmb_quest.place(x=50,y=300,width=200)
        self.cmb_quest.current(0)

        Label(frame,text="Answer",font=("times new roman",15)).place(x=300,y=270)
        self.txt_answer=Entry(frame,font=("times new roman",15))
        self.txt_answer.place(x=300,y=300,width=200)

        Label(frame,text="Password",font=("times new roman",15)).place(x=50,y=350)
        self.txt_pass=Entry(frame,font=("times new roman",15),show="*")
        self.txt_pass.place(x=50,y=380,width=200)

        Label(frame,text="Confirm Password",font=("times new roman",15)).place(x=300,y=350)
        self.txt_cpass=Entry(frame,font=("times new roman",15),show="*")
        self.txt_cpass.place(x=300,y=380,width=200)

        btn_reg=Button(frame,text="Register",command=self.register_data,bg="green",fg="white",font=("times new roman",18)).place(x=120,y=440)
     
        

        Button(frame,text="Login",
               command=self.login_window,
               bg="blue",fg="white",
               font=("times new roman",18)).place(x=300,y=440)

    def login_window(self):
        self.root.destroy()
        import login
        login.main()
        

    def register_data(self):

        if self.txt_fname.get()=="" or self.txt_email.get()=="" or self.cmb_quest.get()=="Select":
            messagebox.showerror("Error","All fields required",parent=self.root)
            return

        if self.txt_pass.get()!=self.txt_cpass.get():
            messagebox.showerror("Error","Passwords do not match",parent=self.root)
            return

        try:
            con = pymysql.connect(
                host="localhost",
                user="root",
                password="",
                database="employee"
            )

            cur = con.cursor()

            cur.execute("SELECT * FROM employee WHERE email=%s",(self.txt_email.get(),))
            row = cur.fetchone()

            if row != None:
                messagebox.showerror("Error","User already exists",parent=self.root)

            else:
                cur.execute(
                    "INSERT INTO employee(f_name,l_name,contact,email,question,answer,password) VALUES(%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.txt_fname.get(),
                        self.txt_lname.get(),
                        self.txt_contact.get(),
                        self.txt_email.get(),
                        self.cmb_quest.get(),
                        self.txt_answer.get(),
                        self.txt_pass.get()
                    )
                )

                con.commit()
                messagebox.showinfo("Success","Registration Successful",parent=self.root)
                self.login_window()

            con.close()

        except Exception as es:
            messagebox.showerror("Error",f"{str(es)}",parent=self.root)


def main():
    root=Tk()
    obj=Register(root)
    root.mainloop()

if __name__=="__main__":
   
    main()