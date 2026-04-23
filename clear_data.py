import sqlite3

con=sqlite3.connect("projectstudent.db")
cur=con.cursor()

cur.execute("DELETE FROM result")

con.commit()
con.close()

print("All old result data deleted")