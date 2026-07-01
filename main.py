from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class StudentSchema(BaseModel):
    code : str
    name : str
    email : str
    age : int = Field(..., gt= 0)

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]



@app.get("/students/{student_id}")
def get_student_by_id(student_id : int):
    if not students:
        raise HTTPException(
            status_code= 404,
            detail= "Chưa có dữ liệu!"
        )
    
    for stu in students:
        if student_id == stu.get("id"):
            return {
                "message": "Lấy dữ liệu thành công!",
                "data": stu
            }
    else:
        raise HTTPException(
            status_code= 404,
            detail= f"Không tìm thấy sinh viên có id {student_id}!"
        )
    
@app.get("/students")
def filter_student(
    keyword: str | None = None,
    min_age: int | None = None,
    max_age: int | None = None
):
    if not students:
        raise HTTPException(
            status_code= 404,
            detail= "Chưa có dữ liệu!"
        )
    
    filter_list = []

    if keyword:
        for stu in students:
            if keyword.lower() in stu.get("name").lower():
                filter_list.append(stu)
    
    if min_age is not None:
        for item in students:
            if min_age <= item.get("age"):
                filter_list.append(item)

    if max_age is not None:
        for item in students:
            if max_age >= item.get("age"):
                filter_list.append(item)

    return filter_list
    
    
@app.post("/students")
def add_student(student : StudentSchema):
    id = len(students) + 1
    
    new_student = {
        "id": id,
        "code": student.code,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)
    return {
        "message": "Thêm dữ liệu thành công!"
    }

@app.put("/students/{student_id}")
def update_student(student_id : int, student : StudentSchema):
    if not students:
        raise HTTPException(
            status_code= 404,
            detail= "Chưa có dữ liệu!"
        )
    
    for stu in students:
        if student_id == stu.get("id"):
            stu['code'] = student.code
            stu['name'] = student.name
            stu['email'] = student.email
            stu['age'] = student.age

            return {
                "message": "Cập nhật dữ liệu thành công!"
            }

    raise HTTPException(
        status_code= 404,
        detail= "Không tìm thấy!"
    )        


@app.delete("/students/{student_id}")
def remove_student(student_id: int):
    for index, student in enumerate(students ):
        if student["id"] == student_id:
            return students .pop(index)
            
    raise HTTPException(status_code=404, detail="Student not found")