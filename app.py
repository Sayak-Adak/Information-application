import os
from fastapi import FastAPI, Form
import mysql.connector
import uvicorn

app = FastAPI()

# MySQL connection
db = mysql.connector.connect(
    host=os.environ.get("DB_HOST", "localhost"),
    user=os.environ.get("DB_USER", "root"),
    password=os.environ.get("DB_PASSWORD", "admin"),
    database=os.environ.get("DB_NAME", "info_form_db")
)

cursor = db.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS user_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fullName VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(20),
    city VARCHAR(100),
    domain VARCHAR(100),
    stream VARCHAR(100),
    bachelorDegree VARCHAR(255),
    masterDegree VARCHAR(255),
    skills VARCHAR(255),
    experience VARCHAR(50),
    currentStatus VARCHAR(50),
    interests TEXT,
    futureGoals TEXT
)
""")
db.commit()

@app.post("/submit")
def submit_form(
    fullName: str = Form(...),
    email: str = Form(...),
    phone: str = Form(None),
    city: str = Form(None),
    domain: str = Form(...),
    stream: str = Form(None),
    bachelorDegree: str = Form(None),
    masterDegree: str = Form(None),
    skills: str = Form(None),
    experience: str = Form(None),
    currentStatus: str = Form(None),
    interests: str = Form(None),
    futureGoals: str = Form(None)
):
    sql = """
        INSERT INTO user_info
        (fullName, email, phone, city, domain, stream, bachelorDegree, masterDegree, skills, experience, currentStatus, interests, futureGoals)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    values = (
        fullName, email, phone, city, domain, stream,
        bachelorDegree, masterDegree, skills, experience,
        currentStatus, interests, futureGoals
    )
    cursor.execute(sql, values)
    db.commit()

    return {"message": "Data saved successfully", "id": cursor.lastrowid}

# Run server inside app.py
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)