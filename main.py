import sqlite3
import pandas as p
database = 'mydatabase.sqlite'
c = sqlite3.connect(database)
print("database opened successfully!!!!")
tables = p.read_sql("""select * from sqlite_master where type = 'table'""", c)
print(tables)