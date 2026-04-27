from langchain_community.document_loaders import TextLoader,PyPDFLoader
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

loader =PyPDFLoader(
    'dl-curriculum.pdf'
)

docs = loader.load()

print(len(docs))

print(docs[0])




