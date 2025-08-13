from langchain_community.document_loaders import CSVLoader
loader = CSVLoader('/Users/harshsatyajitraut/Desktop/Langchain CampusX/9.Document Loaders/Social_Network_Ads.csv')
docs = loader.load()
print(docs[0])
print(len(docs))