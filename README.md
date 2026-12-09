# RAG Project

A step-by-step Retrieval-Augmented Generation (RAG) pipeline that answers questions about an HR policy PDF. It uses LangChain, OpenAI embeddings, Elasticsearch as the vector store, and Claude for answer generation.

## Pipeline

Each script is one stage of the pipeline:

| Script | What it does |
| --- | --- |
| `ingestion.py` | Loads `documents/hr_policy.pdf` and prints the first page and its metadata |
| `cleaning.py` | Normalizes whitespace in the loaded pages |
| `chunking.py` | Splits pages into 500-character chunks with 50-character overlap |
| `embeddings.py` | Embeds a chunk with OpenAI `text-embedding-3-small` |
| `vector_store.py` | Embeds all chunks and stores them in the Elasticsearch index `hr-policy` |
| `retrieval.py` | Runs a similarity search (top 3) for a question |
| `context.py` | Joins the retrieved chunks into one context string |
| `generation.py` | Sends the context and question to Claude and prints the answer |

## Setup

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and add your OpenAI and Anthropic API keys.

3. Start Elasticsearch on `http://localhost:9200`, for example with Docker:

   ```bash
   docker run -d -p 9200:9200 -e "discovery.type=single-node" -e "xpack.security.enabled=false" docker.elastic.co/elasticsearch/elasticsearch:8.19.3
   ```

## Usage

Index the document once, then ask a question:

```bash
python vector_store.py
python generation.py
```

To change the question, edit the `query` variable in `generation.py`.
