# AI Semantic Document Search System

## Project Overview

This project is an AI-powered semantic document search system that retrieves relevant information from stored documents based on the meaning of a user query instead of simple keyword matching.

The system uses modern Natural Language Processing techniques to convert text into vector embeddings and performs similarity search to find the most relevant documents.

## Problem Statement

Traditional search systems rely on keyword matching, which often fails to understand the semantic meaning of a user's query. This project solves the problem by implementing semantic search using vector embeddings.

## Features

* Semantic search based on meaning rather than keywords
* AI-generated embeddings for text
* Fast similarity search using a vector database
* REST API for query processing
* Simple architecture that can be extended to real-world applications

## Technologies Used

* Python
* Flask (Backend API)
* Sentence Transformers (Text Embeddings)
* FAISS (Vector Similarity Search)
* HTML / JavaScript (Frontend interface)

## System Architecture

User Query → Text Embedding → Vector Database Search → Retrieve Similar Documents → Display Results

## Installation and Setup

### 1. Clone the repository

git clone <repository_link>

### 2. Navigate to the project folder

cd ai-document-search

### 3. Create virtual environment

python -m venv .venv

### 4. Activate environment

Windows:
.venv\Scripts\activate

### 5. Install dependencies

python -m pip install -r requirements.txt

### 6. Run the embedding script

python backend/embedding.py

### 7. Start the server

python backend/app.py

## Usage

1. Start the Flask server.
2. Open the frontend interface.
3. Enter a search query.
4. The system converts the query into embeddings and retrieves the most relevant documents.

## Example Query

"What is machine learning?"

## Future Improvements

* Add support for PDF document uploads
* Implement Retrieval Augmented Generation (RAG)
* Improve the frontend UI
* Deploy the application online

## Author

Amrit Raj
B.Tech Computer Science Engineering
