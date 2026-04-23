import sqlite3

con = sqlite3.connect("projectStudent.db")
cur = con.cursor()

cur.execute("DROP TABLE IF EXISTS attendance")

con.commit()
con.close()

print("Old table deleted")