"""
DB Intelligence
نظام تحليل قواعد البيانات الذكي

Backend API
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, Field
from typing import Optional

from datetime import datetime
import platform
import sys

# خدمات قاعدة البيانات
from backend.database_service import (
    get_all_students,
    get_all_courses,
    get_database_summary,
    get_allowed_tables,
    add_new_student
)

# وكيل الذكاء الاصطناعي
from ai_models.ai_agent import DBIntelligenceAgent


# =====================================
# إنشاء تطبيق FastAPI
# =====================================

app = FastAPI(
    title="DB Intelligence",
    description="نظام ذكي لتحليل قواعد البيانات",
    version="1.0.0"
)


# =====================================
# إعداد CORS
# =====================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =====================================
# إنشاء وكيل الذكاء الاصطناعي
# =====================================

agent = DBIntelligenceAgent()


# =====================================
# نماذج البيانات
# =====================================

class StudentCreate(BaseModel):

    name: str = Field(..., min_length=1)

    department: str

    grade: Optional[float] = None


class QuestionRequest(BaseModel):

    question: str = Field(..., min_length=1)


# =====================================
# الصفحة الرئيسية
# =====================================

@app.get("/")
def home():

    return {
        "message": "Welcome to DB Intelligence",
        "status": "running",
        "version": "1.0.0"
    }


# =====================================
# فحص حالة النظام
# =====================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "النظام يعمل بنجاح"
    }


# =====================================
# عرض جميع الطلاب
# =====================================

@app.get("/students")
def get_students():

    try:

        students = get_all_students()

        return {
            "success": True,
            "count": len(students),
            "students": students
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# =====================================
# إضافة طالب جديد
# =====================================

@app.post("/students")
def create_student(student: StudentCreate):

    try:

        result = add_new_student(
            student.name,
            student.department,
            student.grade
        )

        return {
            "success": True,
            "message": "تمت إضافة الطالب بنجاح",
            "student": result
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# =====================================
# عرض جميع المواد
# =====================================

@app.get("/courses")
def get_courses():

    try:

        courses = get_all_courses()

        return {
            "success": True,
            "count": len(courses),
            "courses": courses
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# =====================================
# ملخص قاعدة البيانات
# =====================================

@app.get("/summary")
def database_summary():

    try:

        summary = get_database_summary()

        return {
            "success": True,
            "summary": summary
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# =====================================
# الجداول المسموحة
# =====================================

@app.get("/tables")
def allowed_tables():

    try:

        tables = get_allowed_tables()

        return {
            "success": True,
            "tables": tables
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# =====================================
# معلومات النظام
# =====================================

@app.get("/system")
def system_info():

    return {
        "system": platform.system(),
        "release": platform.release(),
        "python_version": sys.version,
        "server_time": datetime.now().isoformat(),
        "application": "DB Intelligence"
    }


# =====================================
# الذكاء الاصطناعي
# استقبال أسئلة المستخدم وتحليلها
# =====================================

@app.post("/ask")
def ask_database(request: QuestionRequest):

    try:

        result = agent.process_question(
            request.question
        )

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# =====================================
# نهاية API
# =====================================