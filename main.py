import requests
from sqlalchemy import create_engine, Table, Column, Integer , String,MetaData
import urllib
import pandas as pd
from pandas import json_normalize


url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)        # send GET request
data= response.json()              # parse JSO
data = json_normalize(data)
print(data)

data = data[["id","name","username","email","phone","website","address.city","address.street"]]
data.to_csv("api_data.csv")

#URL encode the connection string
params = urllib.parse.quote_plus(
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=DESKTOP-6B6KT5K;"
    "Database=ASSIGNMENT;"
    "Trusted_Connection=yes;"

)

engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")
metadata = MetaData()

#Define table
employees = Table("flattened_json",metadata,
                 Column("id",Integer,primary_key=True,autoincrement=True),
                 Column("name",String(50)),
                 Column("email",String(30)),Column("phone",String(20)))
metadata.create_all(engine)

"""Insert data with automatic commit
with engine.begin() as conn:
    conn.execute(employees.insert().values(name="Charlie",salary = 82000))

#Query Data

with engine.connect() as conn:
    result = conn.execute(employees.select())
    for row in result:
        print(row)"""