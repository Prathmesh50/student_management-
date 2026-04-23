from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

class ViewAttendanceClass:

    def __init__(self,root):

        self.root=root
        self.root.title("View Attendance")
        self.root.geometry("1200x500+80+150")

        # ===== Search Frame =====
        search_frame=Frame(self.root,bg="white")
        search_frame.pack(fill=X,pady=5)

        Label(search_frame,text="Search (Roll / Date):",
              font=("goudy old style",15),
              bg="white").pack(side=LEFT,padx=10)

        self.txt_search=Entry(search_frame,font=("goudy old style",15))
        self.txt_search.pack(side=LEFT,padx=10)

        Button(search_frame,text="Search",
               command=self.search,
               font=("goudy old style",12,"bold"),
               bg="blue",fg="white").pack(side=LEFT,padx=5)

        Button(search_frame,text="Show All",
               command=self.load_data,
               font=("goudy old style",12,"bold"),
               bg="green",fg="white").pack(side=LEFT,padx=5)

        # ===== Table Frame =====
        frame=Frame(self.root)
        frame.pack(fill=BOTH,expand=1)

        scroll_y=Scrollbar(frame,orient=VERTICAL)
        scroll_x=Scrollbar(frame,orient=HORIZONTAL)

        self.table=ttk.Treeview(frame,
            columns=("roll","course","date","status"),
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set,
            show="headings")

        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.pack(side=BOTTOM,fill=X)

        scroll_y.config(command=self.table.yview)
        scroll_x.config(command=self.table.xview)

        # ✅ Correct headings
        self.table.heading("roll",text="Student ID")
        self.table.heading("course",text="Course")
        self.table.heading("date",text="Date")
        self.table.heading("status",text="Status")

        self.table.pack(fill=BOTH,expand=1)

        self.load_data()

    # ===== Load All Data =====
    def load_data(self):

        con=sqlite3.connect("projectStudent.db")
        cur=con.cursor()

        cur.execute("SELECT roll, course, date, status FROM attendance")
        rows=cur.fetchall()

        self.table.delete(*self.table.get_children())

        for r in rows:
            self.table.insert("",END,values=r)

        con.close()

    # ===== Search =====
    def search(self):

        value = self.txt_search.get().strip()

        if value == "":
            messagebox.showerror("Error","Please enter Roll or Date")
            return

        con = sqlite3.connect("projectStudent.db")
        cur = con.cursor()

        cur.execute("""
            SELECT roll, course, date, status FROM attendance 
            WHERE roll LIKE ? OR date LIKE ?
        """, ("%"+value+"%", "%"+value+"%"))

        rows = cur.fetchall()

        if len(rows) == 0:
            messagebox.showerror("Error","No Record Found")
            self.table.delete(*self.table.get_children())
            con.close()
            return

        self.table.delete(*self.table.get_children())

        for r in rows:
            self.table.insert("", END, values=r)

        con.close()


if __name__=="__main__":
    root=Tk()
    obj=ViewAttendanceClass(root)
    root.mainloop()