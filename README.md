\# Hybrid LLM Knowledge Agent (Vector + Graph RAG)



This project implements a \*\*Hybrid Retrieval-Augmented Generation (RAG) system\*\*

combining:



• Vector Search (Qdrant)  

• Knowledge Graph (Neo4j)  

• OCR ingestion for scanned \& handwritten PDFs  

• Multilingual support (English + Arabic)  

• Optional Web Search  

• Local / Bedrock LLM orchestration  



---



\## Architecture



1\) PDFs → OCR (Tesseract)  

2\) Page chunking  

3\) Embedding generation  

4\) Vector storage in Qdrant  

5\) Entity extraction  

6\) Graph construction in Neo4j  

7\) Hybrid retrieval at query time  

8\) LLM synthesis + citations  



---



\## Repository Structure



ai-hybrid-rag/

│

├── app/

│   ├── agents/

│   │   ├── orchestrator.py

│   │   ├── sufficiency.py

│   │   └── local\_llm.py

│   │

│   ├── ingestion/

│   │   ├── ocr.py

│   │   ├── chunker.py

│   │   ├── entities.py

│   │   ├── pdf\_loader.py

│   │   └── \_\_init\_\_.py

│   │

│   ├── retrieval/

│   │   ├── vector\_store.py

│   │   ├── graph\_store.py

│   │   ├── hybrid.py

│   │   └── \_\_init\_\_.py

│   │

│   ├── utils/

│   │   └── json\_guard.py

│   │

│   └── \_\_init\_\_.py

│

├── scripts/

│   ├── ingest\_all\_pdfs.py

│   ├── pdf\_suite\_test.py

│   ├── debug\_qdrant\_ids.py

│   └── debug\_graph.py

│

├── ADEO-AI-Assessment/

│   └── \*.pdf

│

├── screenshots/

│

├── README.md

├── requirements.txt

├── .env.example

└── .gitignore









\## Setup



\### 1️⃣ Create virtual environment

python -m venv .venv

.venv\\Scripts\\activate

pip install -r requirements.txt





\### 2️⃣ Configure environment

copy .env.example .env





\### 3️⃣ OCR dependencies



Install:



• Tesseract OCR  

• Poppler  



Update paths in:



`app/ingestion/ocr.py`



\## Ingest PDFs



python scripts/ingest\_all\_pdfs.py



\## Run Evaluation Suite



python scripts/pdf\_suite\_test.py





---



\## Screenshots To Capture



Add to `/screenshots`:



• Successful ingestion logs  

• Qdrant chunk counts  

• Neo4j graph view  

• Arabic PDF answer  

• Handwritten PDF OCR  

• Hybrid citations  



\# Notes



• Arabic OCR may take longer due to document size  

• Handwritten PDFs depend on OCR quality  

• Qdrant is used locally for zero-cost evaluation  





















