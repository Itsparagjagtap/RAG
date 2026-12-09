from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_elasticsearch import ElasticsearchStore
from langchain_anthropic import ChatAnthropic

load_dotenv()


embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


vector_store = ElasticsearchStore(
    es_url="http://localhost:9200",
    index_name="hr-policy",
    embedding=embedding_model
)


query = "How many days of paternity leave are available?"


results = vector_store.similarity_search(
    query,
    k=3
)

context = "\n\n".join(
    result.page_content
    for result in results
)



llm = ChatAnthropic(
    model="claude-sonnet-4-6",
    temperature=0
)



prompt = f"""
Answer the question using only the provided context.

If the answer is not available in the context,
say that you don't have enough information.

Context:
{context}

Question:
{query}
"""


response = llm.invoke(prompt)

print("Answer:")
print(response.content)