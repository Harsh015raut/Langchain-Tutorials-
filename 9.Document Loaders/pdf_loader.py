from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('/Users/harshsatyajitraut/Desktop/Langchain CampusX/9.Document Loaders/dl-curriculum.pdf')
docs = loader.load()
print(len(docs))
print(docs[0].page_content)
print(docs[0].metadata)