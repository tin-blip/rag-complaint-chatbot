# 🤖 RAG-Powered Complaint Analysis Chatbot for Financial Services

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![Gradio](https://img.shields.io/badge/Gradio-UI-yellow.svg)](https://gradio.app/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📋 Overview

This project builds an intelligent complaint-answering chatbot for CrediTrust Financial, a fast-growing digital finance company serving East African markets. The system transforms raw, unstructured customer complaint data into actionable insights using Retrieval-Augmented Generation (RAG).

### Business Problem
CrediTrust receives thousands of customer complaints monthly across:
- 💳 Credit Cards
- 💰 Personal Loans
- 🏦 Savings Accounts
- 💸 Money Transfers

Product managers, support teams, and compliance officers spend hours manually reading complaints to identify trends. This RAG-powered solution reduces that time from days to minutes.

### Key Features
- 🔍 Semantic Search: Uses vector embeddings to find relevant complaints
- 🤖 AI-Powered Answers: Generates evidence-based responses using LLMs
- 📊 Multi-Product Analysis: Filter and compare across financial products
- 🎯 Source Transparency: Shows retrieved sources for verification
- 💬 Interactive UI: User-friendly interface for non-technical teams

## 🏗️ Project Architecture

┌─────────────────────────────────────────────────────────────┐
│                    User Interface (Gradio)                   │
│                  Ask questions in plain English              │
└──────────────────────────┬──────────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────────┐
│                      RAG Pipeline                            │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────┐ │
│  │   Retriever      │  │   Context       │  │  Generator  │ │
│  │  (Vector Search) │→│   Formatting    │→│   (LLM)     │ │
│  └─────────────────┘  └─────────────────┘  └─────────────┘ │
└──────────────────────────┬──────────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────────┐
│                   Vector Database (ChromaDB)                 │
│          ~1.37 million chunks from 464K complaints           │
└─────────────────────────────────────────────────────────────┘


## 📁 Project Structure

rag-complaint-chatbot/
├── .github/
│   └── workflows/              # CI/CD pipelines
├── .vscode/                    # VS Code settings
├── data/
│   ├── raw/                    # Raw data (ignored by git)
│   │   └── complaints.csv      # CFPB dataset (not tracked)
│   └── processed/              # Processed data
│       └── filtered_complaints_sample.csv
├── notebooks/
│   ├── 01_eda_preprocessing.ipynb    # Task 1: EDA
│   ├── 02_chunking_embedding.ipynb   # Task 2: Chunking & Embeddings
│   └── 03_process_full_dataset.ipynb # Process full dataset
├── src/
│   ├── init.py
│   └── data_loader.py          # Data loading utilities
├── vector_store/               # ChromaDB/FAISS index (ignored)
├── app.py                      # Gradio/Streamlit interface
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore rules
└── README.md                   # This file


## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- 8GB+ RAM (16GB recommended)
- 5GB free disk space for data

### Installation

1. **Clone the repository**
bash
git clone https://github.com/tin_blip/rag-complaint-chatbot.git
cd rag-complaint-chatbot

2. Create virtual environment

bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies

bash
pip install -r requirements.txt

4. Download data

bash
# Download CFPB dataset to data/raw/
python -c "import gdown; gdown.download('https://drive.google.com/uc?id=1zKOyxGlSlwSMPtisPJYUgXUevGn_KWO3', 'data/raw/complaints.csv.zip')"

5. Run EDA notebook

bash
jupyter notebook notebooks/01_eda_preprocessing.ipynb
`

📊 Tasks Completed

Task 1: Exploratory Data Analysis ✅

· Loaded CFPB complaint dataset (50,000 sample)
· Analyzed product distribution
· Examined narrative length distribution
· Filtered to 4 target products
· Cleaned and preprocessed text
· Saved processed data

Key Statistics:

· Original sample: 50,000 complaints
· After filtering: 915 complaints
· Target products: Credit Cards, Personal Loans, Savings Accounts, Money Transfers

Task 2: Text Chunking and Embedding 🚧

· Stratified sampling of 15,000 complaints
· RecursiveCharacterTextSplitter (500 chars, 50 overlap)
· all-MiniLM-L6-v2 embedding model
· ChromaDB vector store
