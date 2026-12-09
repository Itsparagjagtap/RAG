from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_elasticsearch import ElasticsearchStore

load_dotenv()

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vector_store = ElasticsearchStore(
    es_url="http://localhost:9200",
    index_name="hr-policy",
    embedding=embedding_model
)


query = "How many days of sick leave are available?"

results = vector_store.similarity_search(
    query,
    k=3
)

for result in results:
    print(result.page_content)
    print(result.metadata)

