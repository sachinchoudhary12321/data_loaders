from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template='write the summary on {text}',
    input_variables=['text']
)
parser = StrOutputParser()

model = ChatGroq(
    model='qwen/qwen3-32b'
)

loader = TextLoader(
    'cricket.txt',encoding='utf-8'
)

docs = loader.load()

chain = prompt|model|parser

print(chain.invoke({'text':docs[0]}))

# print(docs)
# print(type(docs))
# print(type(docs[0]))
# print(docs[0].metadata)



