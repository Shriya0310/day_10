
import re


class AnswerGenerator:
    def __init__(self, minimum_score=0.015):
        self.minimum_score = minimum_score

    def generate(self, question, results):
        if not results:
            return "I don't know. The provided documents do not contain enough evidence."

        best_result = results[0]

        if best_result["score"] < self.minimum_score:
            return "I don't know. The provided documents do not contain enough evidence."

        text = best_result["chunk"]["text"]

        # Extract useful sentences from the retrieved document
        sentences = re.split(r"(?<=[.!?])\s+", text.strip())
        useful_sentences = [
            sentence.strip()
            for sentence in sentences
            if len(sentence.strip()) > 20
        ]

        if not useful_sentences:
            return "I don't know. The provided documents do not contain enough evidence."

        answer = " ".join(useful_sentences[:3])

        source = best_result["chunk"]["metadata"]["source"]
        page = best_result["chunk"]["metadata"]["page"]

        return (
            f"{answer}\n\n"
            f"Source: {source}, Page: {page}"
        )