
# Week 2 - Provider-Agnostic LLM Client

## Project Description

This project creates a common interface to work with
different Large Language Model providers.

It supports:
1. Gemini API
2. Ollama with llama3.2

## Technologies Used

- Python
- Gemini API
- Ollama
- Requests
- Python-dotenv
- Pytest

## Installation

Create virtual environment:

    python -m venv .venv

Activate environment:

    .\.venv\Scripts\Activate.ps1

Install packages:

    pip install -r requirements.txt

## Run the Project

    python main.py

Choose gemini or ollama.

Enter your question and receive the AI response.

## Run Tests

    python -m unittest -v

## Project Structure

- llm_client.py
- main.py
- test_client.py
- requirements.txt
- .env.example
- .gitignore
- README.md

## Objective

To create a provider-independent LLM application
that can switch between cloud and local AI models.
