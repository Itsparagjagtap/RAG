from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


#load the pdf

pdf_path = 'documents/hr_policy.pdf'

loader = PyPDFLoader(pdf_path)

documents = loader.load()

#create splitter 

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 50,
)

#split the document into chunk 

chunk = splitter.split_documents(documents)

#check the result 

print(f"no of pages : {len(documents)}")
print(f"number of chunks {len(chunk)}")


for chunk in chunk[:3]:
    print(chunk.page_content)
    print(chunk.metadata)