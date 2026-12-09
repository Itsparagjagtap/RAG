from langchain_community.document_loaders import PyPDFLoader


# Path of the PDF we want to ingest
pdf_path = "documents/hr_policy.pdf"


# Create the PDF loader
loader = PyPDFLoader(pdf_path)


# Load the PDF
documents = loader.load()


# Print how many pages/documents were loaded
print(f"Loaded {len(documents)} pages")


# Print the first page
print("\n--- First Page ---")
print(documents[0].page_content)


# Print metadata
print("\n--- Metadata ---")
print(documents[0].metadata)