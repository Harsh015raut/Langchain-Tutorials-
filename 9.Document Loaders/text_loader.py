from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv 

load_dotenv()
model = ChatOpenAI()

prompt = PromptTemplate(
    template='Write a summary for the poem - \n{text}',
    input_variables=['text']
)
parser = StrOutputParser()

loader = TextLoader('/Users/harshsatyajitraut/Desktop/Langchain CampusX/9.Document Loaders/cricket.txt', encoding='utf-8')
docs = loader.load()

print(docs[0])
print(docs[0].page_content)
print(docs[0].metadata)

chain = prompt | model | parser
print(chain.invoke({'text':docs[0].page_content}))