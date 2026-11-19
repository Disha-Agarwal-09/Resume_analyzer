 Resume Analyzer – NLP-Based Resume Matching System

An NLP-powered web application that analyses resumes against job descriptions, evaluates their relevance, identifies matching and missing skills, and provides recommendations to help candidates improve their employability.

-Project Overview

Resume Analyzer is a Python-based web application designed to simplify the resume screening process. It extracts relevant information from uploaded resumes, processes the text using Natural Language Processing (NLP) techniques, and compares it with a given job description.

The application calculates a resume-job similarity score and highlights the skills that match or are missing from the candidate's profile.

-Key Features

  Resume Parsing: Extracts text from PDF resumes using `pdfplumber`.
  Text Preprocessing:Cleans and normalizes extracted text for further analysis.
  Skill Extraction:Identifies technical skills using a predefined skill dictionary and keyword matching.
  Named Entity Recognition: Uses spaCy to identify entities such as organizations and dates.
  Resume Matching: Calculates similarity between resumes and job descriptions using CountVectorizer and Cosine Similarity.
  Skill Gap Analysis:Identifies matching skills and skills missing from the resume.
  Learning Recommendations:Suggests skills candidates can learn to improve their alignment with a job description.

How It Works

The application follows a structured NLP-based processing pipeline:

1. Input:The user uploads a resume in PDF format and provides a job description.
2. Text Extraction:Resume content is extracted using pdfplumber.
3. Text Preprocessing:Extracted text is cleaned and normalized.
4. Skill Extraction:Relevant skills are identified from the resume and job description.
5. Entity Extraction:spaCy identifies relevant named entities.
6. Similarity Calculation:CountVectorizer converts text into numerical vectors, and cosine similarity calculates the textual similarity score.
7. Skill Gap Analysis:The system identifies matched and missing skills.
8. Recommendations:Learning suggestions are generated based on the missing skills.

## 📁 Project Structure


Resume_analyzer/
│
├── app.py                 
├── requirements.txt        
│
├── utils/
│   ├── parser.py          
│   ├── cleaner.py          
│   ├── skills.py           
│   └── matcher.py          
│
├── models/                 
├── static/                 
├── templates/
│   └── index.html         
│
└── uploads/               

Learning Outcomes

Through this project, I explored:

- Practical implementation of NLP techniques.
- PDF parsing and text preprocessing.
- Named Entity Recognition using spaCy.
- Text vectorization and cosine similarity.
- Skill extraction and skill gap analysis.
- Building a web application using Flask.
- Integrating data processing techniques into a practical application.

*Developed as a practical exploration of Python, Natural Language Processing, and intelligent resume analysis.*
