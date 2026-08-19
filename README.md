# AI-Powered PDF Document Analyzer

A web application that allows users to upload PDF documents and perform context-aware Q&A based on the document's content using Anthropic's Claude AI.

## Key Features
- **PDF Text Extraction:** High-performance text parsing from multi-page documents using PyMuPDF.
- **In-Context Q&A:** Contextual query understanding and precise question-answering powered by LLMs.
- **Web Interface:** Lightweight, user-friendly frontend built with Flask.

## Tech Stack
- **Language:** Python
- **LLM Engine:** Anthropic Claude API (In-Context Learning / Prompt Engineering)
- **PDF Parsing:** PyMuPDF (fitz)
- **Web Framework:** Flask

## Installation & Setup
1. Clone the repository.
2. Install the required dependencies:  
   `pip install -r requirements.txt`
3. Create a `.env` file in the root directory and add your API key:  
   `ANTHROPIC_API_KEY=your_actual_api_key_here`
4. Run the application:  
   python app.py
5. Open your browser and navigate to: `http://127.0.0.1:5000`
