from fastapi import FastAPI,HTTPException
from typing import List, Optional
from models import Student, Feedback
from database import students
from nlp_utils import analyze_sentiment, smart_search


# Important: This list must exist

app = FastAPI(
    title = "AI-Powered Student RESTful API",
    version = "1.0.0"
)

@app.get("/")         # for fetch the data from the server
def Home():
    return{"message": "Welcome to the Student Management APi"}

# Create Student (POST)
@app.post("/students", response_model=Student)
def create_student(student: Student):   # student = request body  (JSON)
    students.append(student)
    return student

# GET  All Students
@app.get("/students", response_model=List[Student])
def get_students():
    return students  #list of json list


#GET Student by ID (Path Parameter)
@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    if student_id< 0 or student_id >= len(students):
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return students[student_id]


#Update Student (PUT)

@app.put("/students/{student_id}")  #students/1
def update_student(student_id: int, updated_student:Student):
    # updated_Student store the new request body data

    if student_id < 0 or student_id >= len(students):
        raise HTTPException(
            status_code = 404,
            detail="Student not found"
        )
    
    students[student_id] = updated_student
    # students[1] = new request body data

    return{
        "message": "updated successfully",
        "data": updated_student
    }
# Delete Student (DELETE)
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id < 0 or student_id >= len(students):
        raise HTTPException(
            status_code= 404,
            detail= "Student not found"
        )
    delete_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "data": delete_student
    }

#Filter Students by Course (Query Parameter)

@app.get("/filter")
def filter_students(course: Optional[str] = None):

    if not course:  #course = None/null
        return{"message": "Please provide course query parameter"}
    
    filtered = [ s for s in students if s.course.lower() == course.lower()]
    # API endpoint: /filter?course=ML
    # filter_students(course = ML)
    # s.course.lower() = "ML".lower()
    # on first iteration, what is store in s?
    # {JSON data of index= 0 student}
    # LHS is being up from the students list : s.course
    # RHS is coimg from query parameter
    # eliminating case sensitivity
    # filtered = [onlly those JSON data where course = ML]
    
    # List Comprehension is used to create a list:
    # [formula(loop_var) for loop_var in sequence ]
    # [x*x for x in range(0,10,1)]
    # [0,1,4,9,16,25,36,49,64,81]
    # [x**3 for x in range(0,10,1)]
    # [x for x in range(0,10,1)]
    # students = list of dictionaries

    return {
        "count": len(filtered),
        "students": filtered
    }

#SEARCH Student by NAME ( query parameter)
@app.get("/search") #API endpoint / search?name="mohan"
def search_student(name: str):
    result = [
        s for s in students
        if name.lower() in s.name.lower()
    ]

    if not result:
        raise HTTPException(
            status_code=404,
            detail="No student found with this name"
        )
    return{
        "count": len(result),
        "students": result

    }




# NLP Sentiment Analysis

@app.post("/analyze-feedback")  #API endpoint
def analyze_feedback(feed: Feedback):  # validation: should be a string
    result = analyze_sentiment(feed.text)
    return{
        "text": feed.text,
        "analysis": result
        
    }
# Smart Search
@app.get("/search") # API endpoint
def students(query: str): # query input - string
    results = smart_search(students, query) # students is imported from database.py
    #datatype of results = List
    if not results:
        raise HTTPException(status_code=404, detail="No matching students found")
    
    return {"count": len(results), "students": results} 