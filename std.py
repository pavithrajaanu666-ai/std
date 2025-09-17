from fastapi import FastAPI, Request
import json
import mysql.connector

app = FastAPI()

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="yourwish0!",
    database="input",
    port=3306
)

# POST: Create student
@app.post('/std/')
async def create_user(request: Request):
    data = await request.json()

    s_no = data.get('s_no')
    name = data.get('name')
    age = data.get('age')
    department = data.get('department')
    cutoff = data.get('cutoff')

    cursor = mydb.cursor()
    sql = "INSERT INTO student (s_no, name, age, department, cutoff) VALUES (%s, %s, %s, %s, %s)"
    val = (s_no, name, age, department, cutoff)
    cursor.execute(sql, val)
    mydb.commit()

    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    return {
        "s_no": s_no,
        "name": name,
        "age": age,
        "department": department,
        "cutoff": cutoff
    }

# POST: Update student name by s_no
@app.post('/update/')
async def update(request: Request):
    data = await request.json()

    s_no = data.get('s_no')
    name = data.get('name')

    cursor = mydb.cursor()
    cursor.execute("UPDATE student SET name=%s WHERE s_no=%s", (name, s_no))
    mydb.commit()

    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    return {
        "status": "success",
        "message": f"Updated name to '{name}' for s_no: {s_no}"
    }

# POST: Delete student by s_no
@app.post('/delete/')
async def delete(request: Request):
    data = await request.json()
    s_no = data.get('s_no')

    cursor = mydb.cursor()
    cursor.execute("DELETE FROM student WHERE s_no = %s", (s_no,))
    mydb.commit()

    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    return {
        "status": "success",
        "message": f"Deleted student with s_no: {s_no}"
    }