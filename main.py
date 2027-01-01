
import json

from rag.retrieval import RAGRetriever
from rag.generator import AnswerGenerator
from rag.guardrails import apply_guardrails


with open("questions.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

retriever = RAGRetriever()
generator = AnswerGenerator()

for number, question in enumerate(questions, start=1):
    print("\n" + "=" * 60)
    print(f"Question {number}: {question}")

    results = retriever.retrieve(question)

    retrieved_text = "\n".join(
        result["chunk"]["text"] for result in results
    )

    allowed, guardrail_result = apply_guardrails(
        question,
        retrieved_text
    )

    if not allowed:
        print(guardrail_result)
        continue

    safe_question, safe_context = guardrail_result

    safe_results = results.copy()
    safe_results[0] = {
        **results[0],
        "chunk": {
            **results[0]["chunk"],
            "text": safe_context
        }
    }

    answer = generator.generate(safe_question, safe_results)

    print("\nAnswer:")
    print(answer)
