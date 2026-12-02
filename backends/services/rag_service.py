class RagService:

    def ask_question(
            self,
            question: str
    ):

        return {
            "answer":
            f"Generated answer for {question}"
        }
