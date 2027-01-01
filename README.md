# Day 10 – Grounded Answers and Guardrails

## Overview
Implemented a basic RAG v1 pipeline with grounded answers, source citations and safety guardrails.

## Features
- Hybrid retrieval using BM25 and dense search.
- Answer generation from retrieved document chunks.
- Source and page citations.
- Insufficient-evidence refusal.
- Prompt-injection detection using predefined patterns.
- PII masking for email addresses, Indian phone numbers and Aadhaar-like numbers.

## Testing
- Five predefined prompt-injection tests: 5/5 blocked.
- PII masking tested for email, phone number and Aadhaar-like number.
- Insufficient-evidence refusal test: passed.

## Limitations
- Prompt-injection detection uses predefined regex patterns.
- PII masking covers selected formats only.
- Answer generation extracts sentences rather than using a generative LLM.
- Evidence thresholds need further evaluation.

## Technologies
- Python
- BM25
- Sentence Transformers
- Reciprocal Rank Fusion
- Regular Expressions