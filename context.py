from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_elasticsearch import ElasticsearchStore


# Load API keys
load_dotenv()


# ----------------------------------------
# 1. Create embedding model
# ----------------------------------------

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


# ----------------------------------------
# 2. Connect to Elasticsearch
# ----------------------------------------

vector_store = ElasticsearchStore(
    es_url="http://localhost:9200",
    index_name="hr-policy",
    embedding=embedding_model
)


# ----------------------------------------
# 3. User question
# ----------------------------------------

query = "How many days of paternity leave are available?"


# ----------------------------------------
# 4. Retrieve relevant chunks
# ----------------------------------------

results = vector_store.similarity_search(
    query,
    k=3
)


# ----------------------------------------
# 5. Build context
# ----------------------------------------

context = "\n\n".join(
    result.page_content
    for result in results
)


# ----------------------------------------
# 6. Print context
# ----------------------------------------

print("----- CONTEXT -----")
print(context)