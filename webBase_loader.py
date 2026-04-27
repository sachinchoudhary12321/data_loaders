from langchain_community.document_loaders import TextLoader,PyPDFLoader,WebBaseLoader
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

url = 'https://en.wikipedia.org/wiki/Machine_learning'
loader = WebBaseLoader(url)# 1 document = 1 url
docs = loader.load()
print(docs[0].page_content)

prompt = PromptTemplate(
    template='write a answer of {topic} from the {text}',
    input_variables=['text','topic']
)
model = ChatGroq(
    model='qwen/qwen3-32b'
)
parser = StrOutputParser()

chain = prompt|model|parser
result = chain.invoke({'topic':'over fitting','text':docs[0].page_content})

print(result)
