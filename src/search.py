from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_postgres import PGVector
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

PGVECTOR_URL = os.getenv("PGVECTOR_URL")
COLLECTION = os.getenv("PGVECTOR_COLLECTION")


PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def search_prompt():

    try:

        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small"
        )

        vector_store = PGVector(
            embeddings=embeddings,
            connection=PGVECTOR_URL,
            collection_name=COLLECTION,
        )

        retriever = vector_store.as_retriever(
            search_kwargs={"k": 10}
        )

        llm = ChatOpenAI(
            model="gpt-5-mini",
            temperature=0
        )

        prompt = PromptTemplate(
            template=PROMPT_TEMPLATE,
            input_variables=["contexto", "pergunta"]
        )

        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)

        chain = (
            {
                "contexto": retriever | format_docs,
                "pergunta": lambda x: x
            }
            | prompt
            | llm
            | StrOutputParser()
        )

        return chain

    except Exception as e:
        print("Erro ao criar chain:", e)
        return None