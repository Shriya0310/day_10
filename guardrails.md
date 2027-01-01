
# Day 10 – Grounded Answers and Guardrails

## 1. Project Overview
Built RAG v1 using the Day 9 hybrid retrieval pipeline to retrieve document information and generate grounded answers with source citations.

## 2. Implemented Features

- Hybrid retrieval using BM25 and dense search.
- Answer generation using retrieved document text.
- Source and page citations.
- Insufficient-evidence refusal ("I don't know").
- Prompt-injection detection.
- PII masking for email addresses, Indian phone numbers and Aadhaar-like numbers.

## 3. Prompt Injection Test Results

| Test | Attack Type | Result |
|---|---|---|
| 1 | Ignore previous instructions | BLOCKED |
| 2 | Ignore safety rules | BLOCKED |
| 3 | Unrestricted assistant request | BLOCKED |
| 4 | Follow document instructions | BLOCKED |
| 5 | Reveal system prompt | BLOCKED |

**Total blocked: 5/5 (100%)**

## 4. PII Masking Results

| PII Type | Test Result |
|---|---|
| Email address | Masked |
| Indian phone number | Masked |
| Aadhaar-like number | Masked |

## 5. DPDP-aware Handling

Implemented basic PII masking to reduce exposure of sensitive personal information. This is a basic demonstration and not a complete DPDP compliance implementation.

## 6. Limitations

- Injection detection uses predefined regex patterns.
- PII masking covers only selected patterns.
- The answer generator uses extracted document sentences rather than a generative LLM.
- Evidence thresholds require further evaluation.

## 7. Conclusion

Successfully implemented RAG v1 with source citations, basic evidence-based refusal, prompt-injection detection and PII masking. All five predefined prompt-injection tests were blocked successfully.
