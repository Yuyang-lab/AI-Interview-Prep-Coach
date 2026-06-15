# AI Interview Prep Coach

## Overview

AI Interview Prep Coach is a web application that analyzes a candidate's resume against a job description and generates personalized interview preparation insights.

The application uses NLP sentence embeddings to calculate semantic similarity between resumes and job postings, identifies skill gaps, generates interview questions, and provides resume improvement suggestions.

## Features

* Resume PDF Upload
* PDF Text Extraction
* Job Description Analysis
* Semantic Match Score using Sentence Transformers
* Technical Skill Matching
* Missing Skill Detection
* Resume Improvement Suggestions
* Technical Interview Questions
* Behavioral Interview Questions
* Final Interview Preparation Report

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### NLP / Machine Learning

* Sentence Transformers
* all-MiniLM-L6-v2
* Scikit-learn

### Document Processing

* pdfplumber

## Project Architecture

Resume PDF
→ Text Extraction
→ Skill Extraction
→ Embedding Generation
→ Similarity Scoring
→ Skill Gap Analysis
→ Interview Question Generation
→ Final Report

## Example Output

* Match Score: 42.7%
* Missing Skills: Testing
* Resume Suggestions
* Technical Questions
* Behavioral Questions
* Interview Preparation Report

## Future Improvements

* LLM-generated feedback reports
* PDF export functionality
* Job posting URL parsing
* Resume keyword optimization
* Streamlit Cloud deployment

## Author

Yuyang Liu
Computer Engineering Student
Cal Poly
