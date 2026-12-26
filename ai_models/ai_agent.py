"""
DB Intelligence
AI Agent
وكيل الذكاء الاصطناعي لتحليل قواعد البيانات
"""

from ai_models.query_classifier import QueryClassifier
from ai_models.response_generator import ResponseGenerator

from backend.database_service import (
    get_all_students,
    get_all_courses,
    get_database_summary
)


class DBIntelligenceAgent:

    def __init__(self):

        self.classifier = QueryClassifier()
        self.generator = ResponseGenerator()

    def process_question(self, question):

        # 1. تصنيف السؤال
        classification = self.classifier.classify(question)

        intent = classification["intent"]

        if intent == "unknown":

            return {
                "success": False,
                "question": question,
                "intent": intent,
                "answer": classification["message"]
            }

        # 2. جلب البيانات من قاعدة البيانات
        try:

            data = {
                "students": get_all_students(),
                "courses": get_all_courses(),
                "summary": get_database_summary()
            }

            # 3. توليد الإجابة
            answer = self.generator.generate(
                intent,
                data
            )

            # 4. إرجاع النتيجة
            return {
                "success": True,
                "question": question,
                "intent": intent,
                "confidence": classification["confidence"],
                "answer": answer
            }

        except Exception as error:

            return {
                "success": False,
                "question": question,
                "intent": intent,
                "answer": "حدث خطأ أثناء تحليل قاعدة البيانات.",
                "error": str(error)
            }


if __name__ == "__main__":

    agent = DBIntelligenceAgent()

    question = "كم عدد الطلاب؟"

    result = agent.process_question(question)

    print("\nنتيجة التحليل:")
    print(result)