#რატომღაც არ იწერება

#სავარჯიშო 1
#from fastapi import FastAPI, status
# from pydantic import BaseModel, EmailStr, Field
#
# app = FastAPI(title="Contact Form API")
#
#
# class ContactCreate(BaseModel):
#     name: str = Field(..., min_length=2, max_length=50)
#     email: EmailStr
#     message: str = Field(..., min_length=10, max_length=500)
#     phone: str | None = None
#
#
# contacts: list[ContactCreate] = []
#
#
# @app.post("/contact", status_code=status.HTTP_201_CREATED)
# def create_contact(contact: ContactCreate) -> dict[str, str]:
#     contacts.append(contact)
#     return {
#         "message": f"მადლობა, {contact.name}! პასუხს მოგწერთ: {contact.email}"
#     }
#
#
# @app.get("/contact/count", status_code=status.HTTP_200_OK)
# def get_contact_count() -> dict[str, int]:
#     return {"count": len(contacts)}

#სავარჯიშო 2
# from datetime import date
# from typing import Optional
# from fastapi import FastAPI, HTTPException, status
# from pydantic import BaseModel, EmailStr, Field
#
# app = FastAPI()
#
# class EmployeeBase(BaseModel):
#     full_name: str = Field(..., min_length=3)
#     email: EmailStr
#     hired_at: date
#
#
# class EmployeeCreate(EmployeeBase):
#     salary: float = Field(..., gt=0)
#     hr_note: Optional[str] = None
#
#
# class EmployeeOut(EmployeeBase):
#     id: int
#
# employees_db: list[dict] = []
# next_id: int = 1
#
# @app.post("/employees", response_model=EmployeeOut, status_code=status.HTTP_201_CREATED)
# def create_employee(employee: EmployeeCreate):
#     global next_id
#
#     new_employee = {
#         "id": next_id,
#         **employee.model_dump()
#     }
#     employees_db.append(new_employee)
#     next_id += 1
#
#     return new_employee
#
# @app.get("/employees", response_model=list[EmployeeOut])
# def get_employees():
#     return employees_db
#
#
# @app.get("/employees/{employee_id}", response_model=EmployeeOut)
# def get_employee(employee_id: int):
#     for emp in employees_db:
#         if emp["id"] == employee_id:
#             return emp
#
#     raise HTTPException(
#         status_code=status.HTTP_404_NOT_FOUND,
#         detail="თანამშრომელი ვერ მოიძებნა"
#     )