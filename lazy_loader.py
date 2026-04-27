from langchain_community.document_loaders import TextLoader,PyPDFLoader,DirectoryLoader
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

loader = DirectoryLoader(
    path='books'
    ,glob='*.pdf',
    loader_cls=PyPDFLoader
)

# docs = loader.load() it takes more time

docs = loader.lazy_load()
for documnet in docs:
    print(documnet.metadata)

