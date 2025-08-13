from langchain_openai import ChatOpenAI 
from langchain_core.prompts import PromptTemplate 
from langchain.schema.runnable import RunnableLambda,RunnableSequence,RunnablePassthrough,RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv 

load_dotenv()

def word_counter(text):
    return len(text.split())

model = ChatOpenAI()

parser = StrOutputParser()

prompt = PromptTemplate(
    template = 'Write a joke on {topic}',
    input_variables = ['topic']
)
joke_gen_chain = RunnableSequence(prompt,model,parser)

parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'word_count':RunnableLambda(word_counter)
})
final_chain = RunnableSequence(joke_gen_chain,parallel_chain)
result = (final_chain.invoke({'topic':'AI'}))
final_result = """{} \nword count - {}""".format(result['joke'],result['word_count'])
print(final_result)