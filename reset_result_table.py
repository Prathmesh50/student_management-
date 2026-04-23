import sqlite3

con = sqlite3.connect("projectstudent.db")
cur = con.cursor()

cur.execute("DROP TABLE IF EXISTS result")

con.commit()
con.close()

print("Old result table deleted successfully")