from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema

load_dotenv()



model = ChatOpenAI()
schema = [
    ResponseSchema(name='fact_1',description= 'Fact 1 about the Topic'),
    ResponseSchema(name='fact_2',description= 'Fact 2 about the Topic'),
    ResponseSchema(name='fact_3',description= 'Fact 3 about the Topic')
]
parser = StructuredOutputParser.from_response_schemas(schema)
template = PromptTemplate(
    template="Give 3 facts about the {topic} \n {format_instruction}",
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)
# prompt = template.invoke({'topic':'black hole'})
# result = model.invoke(prompt)
# final_result = parser.parse(result.content)
chain = template | model | parser
result = chain.invoke({'topic':'black hole'})
print(result)