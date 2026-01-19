import os
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import mysql.connector
import uvicorn

app = FastAPI()

# Serve static files (CSS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

db = None
cursor = None

@app.on_event("startup")
def startup_db():
    global db, cursor
    db = mysql.connector.connect(
        host=os.environ.get("DB_HOST", "mysql"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", "admin"),
        database=os.environ.get("DB_NAME", "info_form_db")
    )
    cursor = db.cursor()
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

# ✅ HOME PAGE (HTML)
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

# ✅ FORM SUBMISSION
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
    cursor.execute("""
        INSERT INTO user_info
        (fullName, email, phone, city, domain, stream,
         bachelorDegree, masterDegree, skills, experience,
         currentStatus, interests, futureGoals)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        fullName, email, phone, city, domain, stream,
        bachelorDegree, masterDegree, skills, experience,
        currentStatus, interests, futureGoals
    ))
    db.commit()
    return {"message": "Data saved successfully"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

