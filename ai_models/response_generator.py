"""
DB Intelligence
Response Generator
مولد إجابات المستخدم
"""


class ResponseGenerator:

    def generate(self, intent, data):

        if intent == "count_students":
            return self.count_students(data)

        elif intent == "list_students":
            return self.list_students(data)

        elif intent == "count_courses":
            return self.count_courses(data)

        elif intent == "list_courses":
            return self.list_courses(data)

        elif intent == "average_grades":
            return self.average_grades(data)

        elif intent == "high_grades":
            return self.high_grades(data)

        elif intent == "database_summary":
            return self.database_summary(data)

        else:
            return "عذرًا، لم أتمكن من فهم السؤال."


    def count_students(self, data):

        students = data.get("students", [])

        return "إجمالي عدد الطلاب هو: {} طالب.".format(
            len(students)
        )


    def list_students(self, data):

        students = data.get("students", [])

        if not students:
            return "لا يوجد طلاب في قاعدة البيانات."

        result = "قائمة الطلاب:\n"

        for student in students:
            result += "- {}\n".format(
                student.get("name", "غير معروف")
            )

        return result


    def count_courses(self, data):

        courses = data.get("courses", [])

        return "إجمالي عدد المواد هو: {} مادة.".format(
            len(courses)
        )


    def list_courses(self, data):

        courses = data.get("courses", [])

        if not courses:
            return "لا توجد مواد في قاعدة البيانات."

        result = "قائمة المواد:\n"

        for course in courses:
            result += "- {}\n".format(
                course.get("name", "غير معروف")
            )

        return result


    def average_grades(self, data):

        students = data.get("students", [])

        grades = []

        for student in students:

            grade = student.get("grade")

            if grade is not None:
                try:
                    grades.append(float(grade))
                except (ValueError, TypeError):
                    pass

        if not grades:
            return "لا توجد درجات لحساب المتوسط."

        average = sum(grades) / len(grades)

        return "متوسط درجات الطلاب هو: {:.2f}".format(
            average
        )


    def high_grades(self, data):

        students = data.get("students", [])

        if not students:
            return "لا يوجد طلاب في قاعدة البيانات."

        result = "الطلاب الذين لديهم درجات:\n"

        found = False

        for student in students:

            grade = student.get("grade")

            if grade is not None:

                try:
                    grade = float(grade)

                    if grade >= 90:

                        result += "- {} : {}\n".format(
                            student.get("name", "غير معروف"),
                            grade
                        )

                        found = True

                except (ValueError, TypeError):
                    pass

        if not found:
            return "لا يوجد طلاب بدرجات 90 أو أعلى."

        return result


    def database_summary(self, data):

        summary = data.get("summary", {})

        result = "ملخص قاعدة البيانات:\n"

        for key, value in summary.items():

            result += "- {} : {}\n".format(
                key, value
            )

        return result


if __name__ == "__main__":

    generator = ResponseGenerator()

    sample_data = {
        "students": [
            {
                "name": "أحمد",
                "grade": 95
            },
            {
                "name": "محمد",
                "grade": 85
            }
        ],

        "courses": [
            {
                "name": "برمجة"
            },
            {
                "name": "قواعد بيانات"
            }
        ],

        "summary": {
            "عدد الطلاب": 2,
            "عدد المواد": 2
        }
    }

    result = generator.generate(
        "count_students",
        sample_data
    )

    print(result)