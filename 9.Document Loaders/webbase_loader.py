from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI 
from langchain_core.prompts import PromptTemplate 
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv 

load_dotenv()
model = ChatOpenAI()

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text -\n{text}',
    input_variables=['question','text']
)
parser = StrOutputParser()

url = 'https://www.amazon.in/Apple-MacBook-Laptop-12%E2%80%91core-16%E2%80%91core/dp/B0DLHQC28P/ref=sr_1_4?crid=4E0JE86JNKK&dib=eyJ2IjoiMSJ9.PR-ii4ggT-BoJS6wDAVhuclo2emQ-EdEidiT0-0lxHR-yYimRfzFfXCbrKf00fz0LJVfE4QbSoO_fxW761_2bdTKw46QVcYNhDGsUiNU0xGZwwxZlUrx6ZoT-h5tltsC7378Dv2sZc8u7ffPPYqflmBcMPfz22aASZ3sq1uSoHpUZhHsCrjBwbRhAae9EYZfefLHtyLNw3rNv-TH4fzhuOTrKcnVZT2K6rUqPUURlXM.3iZ6-vheNyCdlGa_CWmDvQS4WZWk6tlKU30Mdb2X0t8&dib_tag=se&keywords=macbook+pro+m4&qid=1750832019&sprefix=mac%2Caps%2C246&sr=8-4'
loader = WebBaseLoader(url)
docs = loader.load()
chain = prompt | model | parser
print(chain.invoke({'question':'What is the peak brightness if this product','text':docs[0].page_content}))
# print(len(docs))
# print(docs[0].page_content)