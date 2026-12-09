from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings


load_dotenv()


#document loader
pdf_path = 'documents/hr_policy.pdf'

loader = PyPDFLoader(pdf_path)

documents = loader.load()


#document splitter 
splitter  = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 50,
)

chunk = splitter.split_documents(documents)


#create embedding model 

embedding_model = OpenAIEmbeddings(
     model="text-embedding-3-small"
)


# 4. Embed the first chunk

vector = embedding_model.embed_query(
    chunk[0].page_content
)   


print(chunk[0].page_content)
print(len(vector))
print(vector[:10])
