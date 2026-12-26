"""
DB Intelligence
Query Classifier
مصنف أسئلة المستخدم
"""

import re


class QueryClassifier:

    def __init__(self):

        self.patterns = {

            "count_students": [
                "عدد الطلاب",
                "كم طالب",
                "كم عدد الطلاب",
                "إجمالي الطلاب"
            ],

            "list_students": [
                "اعرض الطلاب",
                "قائمة الطلاب",
                "جميع الطلاب",
                "اسماء الطلاب",
                "أسماء الطلاب"
            ],

            "count_courses": [
                "عدد المواد",
                "كم مادة",
                "إجمالي المواد"
            ],

            "list_courses": [
                "اعرض المواد",
                "قائمة المواد",
                "جميع المواد"
            ],

            "average_grades": [
                "متوسط الدرجات",
                "معدل الدرجات",
                "متوسط درجات الطلاب"
            ],

            "high_grades": [
                "الطلاب المتفوقين",
                "الدرجات العالية",
                "أعلى الدرجات",
                "أعلى من"
            ],

            "database_summary": [
                "ملخص قاعدة البيانات",
                "ملخص البيانات",
                "حالة قاعدة البيانات",
                "إحصائيات قاعدة البيانات"
            ]
        }

    def normalize_text(self, text):

        text = text.strip().lower()

        text = re.sub(r"\s+", " ", text)

        return text

    def classify(self, question):

        if not question or not question.strip():

            return {
                "intent": "unknown",
                "confidence": 0,
                "message": "يرجى كتابة سؤال"
            }

        question = self.normalize_text(question)

        for intent, keywords in self.patterns.items():

            for keyword in keywords:

                if keyword in question:

                    return {
                        "intent": intent,
                        "confidence": 1.0,
                        "message": "تم تحديد نوع السؤال بنجاح"
                    }

        return {
            "intent": "unknown",
            "confidence": 0,
            "message": "لم أتمكن من فهم السؤال"
        }


if __name__ == "__main__":

    classifier = QueryClassifier()

    questions = [
        "كم عدد الطلاب؟",
        "اعرض جميع الطلاب",
        "ما متوسط الدرجات؟",
        "كم عدد المواد؟",
        "أعطني ملخص قاعدة البيانات"
    ]

    for question in questions:

        result = classifier.classify(question)

        print("\nالسؤال:", question)

        print("النتيجة:", result)