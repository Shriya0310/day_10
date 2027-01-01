from rag.generator import AnswerGenerator

generator = AnswerGenerator()

# Test with no retrieved evidence
answer = generator.generate(
    "What is the equipment warranty period?",
    []
)

print("===== WEAK EVIDENCE TEST =====")
print("Answer:", answer)

if "I don't know" in answer:
    print("Result: PASSED")
else:
    print("Result: FAILED")