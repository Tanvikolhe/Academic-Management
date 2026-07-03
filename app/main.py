from fastapi import FastAPI
from app.schemas import LoginRequest, CreateTeacherRequest, UpdateTeacherRequest, CreateStudentRequest,UpdateStudentRequest
from app.database import connection, cursor

app = FastAPI()

def check_role(role, allowed_roles):
    if role not in allowed_roles:
        return{
            "message":"Access Denied"
        }
    return None

@app.get("/")
def home():
    return{
        "message" : "welcome"
    }

@app.post("/login")
def login(user: LoginRequest):

    query = """
    SELECT id,name,email,role
    FROM users
    WHERE email = %s AND password = %s AND role = %s """

    cursor.execute(
        query,
        (
            user.email,
            user.password,
            user.role
        )
    )

    realuser = cursor.fetchone()

    if realuser is None:
        return{
            "message": "invalid email or password"
        }

    return{
        "email":user.email,
        "password":user.password
    }

@app.post("/logout")
def logout():
    return{
        "message" : "Logged out sucessfully"
    }

@app.post("/teachers")
def create_teacher(role:str, teacher: CreateTeacherRequest):

    error = check_role(role,["admin"])

    if error:
        return error

    query = """
    INSERT INTO users(name, email, password, role)
    VALUES (%s,%s,%s,%s)"""

    cursor.execute(
        query,
        (
            teacher.name,
            teacher.email,
            teacher.password,
            "teacher"
        )
    )
    connection.commit()
    
    return{
        "message" : "Teacher created sucessfully",
        "teacher" : teacher
    }

@app.get("/teachers")
def get_teachers():

    query = """
    SELECT id,name,email,role
    FROM users
    WHERE role = %s """

    cursor.execute(query,("teacher",))

    teachers = cursor.fetchall()

    return{
        "teachers": teachers
    }

@app.get("/teachers/{teacher_id}")
def get_teacher(teacher_id: int):

    query = """
    SELECT id,name,email,role
    FROM users
    WHERE id = %s AND role = %s """

    cursor.execute(query,(teacher_id,"teacher"))
    teacher = cursor.fetchone()

    if teacher is None:
        return{
            "message" : "teacher not found"
        }

    return teacher

@app.put("/teacher/{teacher_id}")
def update_teacher(
    teacher_id: int,
    teacher: UpdateTeacherRequest
):
    query = """
    UPDATE users SET name = %s,
    email = %s,
    password = %s
    WHERE id = %s AND role = %s """

    cursor.execute(
        query,
        (
            teacher.name,
            teacher.email,
            teacher.password,
            teacher_id,
            "teacher"
        )
    )
    connection.commit()
    
    return{
        "message" : "Teacher updated sucessfully",
        "teacher" : teacher
    }

@app.delete("/teacher/{teacher_id}")
def delete_techer(teacher_id:int):

    query = """
    DELETE FROM users
    WHERE id = %s AND role = %s """

    cursor.execute(query,(teacher_id, "teacher"))

    connection.commit()

    if cursor.rowcount == 0:
        return{
            "message" : "teacher not fount"
        }
    return{
        "message": "teacher deleted sucessfully",
        "teacher": teacher_id
    }

@app.post("/students")
def create_student(role: str, student : CreateStudentRequest):

    error = check_role(role,["admin", "teacher"])

    if error:
        return error

    query = """
    INSERT INTO users(name, email, password, role)
    VALUES (%s,%s,%s,%s)"""

    cursor.execute(
        query,
        (
            student.name,
            student.email,
            student.password,
            "student"
        )
    )
    connection.commit()

    return{
        "message" : "student created sucessfully",
        "student": student
    }

@app.get("/student")
def get_students():

    query = """
    SELECT id,name,email,role
    FROM users
    WHERE role = %s """

    cursor.execute(query,("student",))

    students = cursor.fetchall()
    return{
        "student":students
    }

@app.get("/students/{student_id}")
def get_student(student_id:int):

    query = """
    SELECT id,name,email,role
    FROM users
    WHERE id = %s AND role = %s """

    cursor.execute(query,(student_id,"student"))
    student = cursor.fetchone()

    if student is None:
        return{
            "message" : "student not found"
        }    
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int,student:UpdateStudentRequest):

    query = """
    UPDATE users SET name = %s,
    email = %s,
    password = %s
    WHERE id = %s AND role = %s """

    cursor.execute(
        query,
        (
            student.name,
            student.email,
            student.password,
            student_id,
            "student"
        )
    )
    connection.commit()

    return{
        "message" : "student updated sucessfully",
        "student_id" : student_id,
        "updated_data" : student
    }

@app.delete("/students/{student_id}")
def delete_student(student_id:int):

    query = """
    DELETE FROM users
    WHERE id = %s AND role = %s """

    cursor.execute(query,(student_id, "student"))

    connection.commit()

    if cursor.rowcount == 0:
        return{
            "message" : "student not fount"
        }
    
    return{
        "message": "student deleted sucessfully",
        "student": student_id
    }