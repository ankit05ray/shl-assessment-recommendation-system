# SHL Assessment Recommendation System

AI-powered system that recommends relevant SHL assessments based on job descriptions using semantic search, FAISS vector retrieval, and a retrieval-augmented architecture.

## Overview

This project analyzes job descriptions or natural language queries and recommends the most relevant SHL assessments using a semantic retrieval pipeline.

The system converts job descriptions into vector embeddings and retrieves the most relevant assessments from a vector database using similarity search.

The goal of this project is to automate the process of identifying appropriate SHL assessments for hiring workflows.


## Data Collection

The dataset used in this project was **collected by scraping the SHL assessment catalog from the SHL website**.

A custom Python scraping pipeline was built to extract information such as:

- Assessment Name
- Assessment Description
- Assessment URL
- Assessment Categories
- Skills Evaluated

The collected data was then cleaned and structured before generating embeddings for semantic search.

### Data Pipeline


SHL Website
↓
Web Scraping (Requests + BeautifulSoup)
↓
Raw Assessment Data
↓
Data Cleaning & Processing
↓
Embedding Generation
↓
FAISS Vector Database



## Features

- Automated data collection using web scraping
- Semantic search using SentenceTransformers
- FAISS vector database for fast similarity retrieval
- FastAPI backend API
- Interactive frontend interface
- RAG-style retrieval architecture
- Dynamic UI displaying recommended assessments and scores


## System Architecture


User Query
↓
Query Embedding
↓
FAISS Vector Search
↓
Top Matching Assessments
↓
FastAPI Backend
↓
Frontend UI Display



## Tech Stack

### Backend

- Python
- FastAPI
- SentenceTransformers
- FAISS
- LangChain

### Frontend

- HTML
- CSS
- JavaScript

### Machine Learning

- Semantic Embeddings
- Vector Similarity Search
- Retrieval-Augmented Architecture

### Data Processing

- Requests
- BeautifulSoup
- Pandas


## Project Structure


shl-assessment-recommendation-system

frontend/ # Web interface
rag/ # Retrieval pipeline components
src/ # Data scraping and preprocessing scripts
data/ # Dataset files
api.py # FastAPI server
retrieval.py # Recommendation logic
requirements.txt # Python dependencies
README.md



## Installation

Clone the repository:


git clone https://github.com/ankit05ray/shl-assessment-recommendation-system.git
cd shl-assessment-recommendation-system

Install dependencies:

pip install -r requirements.txt
Run the Application

Start the backend server:

uvicorn api:app --reload

Run the frontend:

cd frontend
python3 -m http.server 5500

Open the application in your browser:

http://localhost:5500
Example Query
Looking for a software engineer with strong problem solving and coding skills

Example recommended assessments:

SHL Coding Assessment
Logical Reasoning Test
Numerical Reasoning Test
Future Improvements

Cross-Encoder reranking for improved recommendation accuracy

Knowledge graph integration

Skill extraction from job descriptions

Improved embedding models

Evaluation metrics for recommendation quality

Author

Ankit Ray

B.Tech Computer Science Engineering
AI / ML Enthusiast
