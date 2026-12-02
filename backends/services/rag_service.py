class RagService:

    def generate_answer(
            self,
            question: str
    ):

        return {
            "answer":
            f"Generated answer for: {question}",

            "source":
            "sample-document.pdf"
        }
