"""
DB Intelligence
نظام تحليل قواعد البيانات الذكي

Backend Package
"""

__version__ = "1.1.0"

__author__ = "DB Intelligence Team"

__description__ = "Intelligent Database Analysis System"

# Backend Package Initialization

from backend.database_service import (
    get_all_students,
    get_all_courses,
    get_database_summary,
    get_allowed_tables,
    add_new_student
)