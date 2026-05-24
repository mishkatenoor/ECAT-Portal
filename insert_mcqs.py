#!/usr/bin/env python
"""
Insert sample MCQ data into Supabase.
Set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY before running:
    $env:SUPABASE_URL = "https://..."
    $env:SUPABASE_SERVICE_ROLE_KEY = "eyJ..."
    python insert_mcqs.py
"""

import os
from supabase import create_client
from postgrest.exceptions import APIError

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_SERVICE_ROLE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

if not SUPABASE_URL or not SUPABASE_SERVICE_ROLE_KEY:
    print("ERROR: Set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in environment")
    exit(1)

supabase = create_client(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY)

# Sample MCQ data - answers cleaned to just A/B/C/D
mcqs = [
    {
        "question": "Python is a?",
        "option1": "A: Snake",
        "option2": "B: Programming Language",
        "option3": "C: Car",
        "option4": "D: Game",
        "answer": "B"
    },
    {
        "question": "Which loop repeats a fixed number of times?",
        "option1": "A: if",
        "option2": "B: for",
        "option3": "C: else",
        "option4": "D: break",
        "answer": "B"
    },
    {
        "question": "HTML stands for?",
        "option1": "A: Hyper Text Markup Language",
        "option2": "B: High Text Machine Language",
        "option3": "C: Home Tool Markup Language",
        "option4": "D: None",
        "answer": "A"
    },
    {
        "question": "Which is a database?",
        "option1": "A: Flask",
        "option2": "B: Supabase",
        "option3": "C: HTML",
        "option4": "D: CSS",
        "answer": "B"
    },
    {
        "question": "CPU stands for?",
        "option1": "A: Central Processing Unit",
        "option2": "B: Computer Power Unit",
        "option3": "C: Central Program Utility",
        "option4": "D: Control Processing User",
        "answer": "A"
    },
    {
        "question": "Which is a programming language?",
        "option1": "A: Python",
        "option2": "B: HTML",
        "option3": "C: CSS",
        "option4": "D: XML",
        "answer": "A"
    },
    {
        "question": "What does RAM stand for?",
        "option1": "A: Random Access Memory",
        "option2": "B: Read Access Memory",
        "option3": "C: Run Access Memory",
        "option4": "D: Rapid Action Memory",
        "answer": "A"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "option1": "A: //",
        "option2": "B: <!-- -->",
        "option3": "C: #",
        "option4": "D: **",
        "answer": "C"
    },
    {
        "question": "Flask is used for?",
        "option1": "A: Database",
        "option2": "B: Web Framework",
        "option3": "C: Game Engine",
        "option4": "D: OS",
        "answer": "B"
    },
    {
        "question": "HTTP stands for?",
        "option1": "A: Hyper Text Transfer Protocol",
        "option2": "B: High Transfer Text Protocol",
        "option3": "C: Hyper Tool Transfer Process",
        "option4": "D: None",
        "answer": "A"
    }
]

print(f"Inserting {len(mcqs)} MCQs into Supabase...")

for i, mcq in enumerate(mcqs, 1):
    try:
        supabase.table("mcqs").insert(mcq).execute()
        print(f"  ✓ Question {i}: {mcq['question']}")
    except APIError as e:
        print(f"  ✗ Question {i} failed: {e}")
    except Exception as e:
        print(f"  ✗ Question {i} error: {type(e).__name__}: {e}")

print("\n✓ MCQ data insertion complete!")
