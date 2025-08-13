from langchain_openai import OpenAIEmbeddings 
from dotenv import load_dotenv 

load_dotenv()
documents = [
    "My name is Harsh",
    "I live in Pune",
    "My state is Maharashtra"
]
embedding = OpenAIEmbeddings(model="text-embedding-3-large",dimensions=32)
result = embedding.embed_documents(documents)
print(str(result)) 