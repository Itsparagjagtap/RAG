import re 
from langchain_community.document_loaders import PyPDFLoader

pdf_path = 'documents/hr_policy.pdf'

loader = PyPDFLoader(pdf_path)

documents = loader.load()

for document in documents:
    text = document.page_content

        # Replace multiple spaces/tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Replace 3 or more newlines with 2 newlines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove leading/trailing whitespace
    text = text.strip()

    # Put the cleaned text back into the Document
    document.page_content = text

    for document in documents:

     print("\n-----------------------------")

     print(document.page_content)

     print("\nMetadata:")
     print(document.metadata)