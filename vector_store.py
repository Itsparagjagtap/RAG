from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_elasticsearch import ElasticsearchStore

load_dotenv()

loader = PyPDFLoader('documents/hr_policy.pdf')
documents = loader.load()


splitter  = RecursiveCharacterTextSplitter(
    chunk_size= 500,
    chunk_overlap= 50,
)

chunks = splitter.split_documents(documents)

embedding_model  = OpenAIEmbeddings(
    model = 'text-embedding-3-small'
)

vector_store = ElasticsearchStore(
    es_url="http://localhost:9200",
    index_name="hr-policy",
    embedding=embedding_model
)


vector_store.add_documents(chunks)

print(f"Added {len(chunks)} chunks to Elasticsearch")


