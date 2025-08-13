from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('9.Document Loaders/dl-curriculum.pdf')
docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size = 200,
    chunk_overlap = 50,
    separator=''
)
result = splitter.split_documents(docs)
print(result[0].page_content)
print("chunk 2:",result[1].page_content)