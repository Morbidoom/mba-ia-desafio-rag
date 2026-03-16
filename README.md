# Desafio MBA - Ingestão e Busca com RAG

## 📌 Descrição

Este projeto implementa um pipeline de **RAG (Retrieval Augmented Generation)** utilizando **Python, LangChain, OpenAI e PostgreSQL com pgvector**.

O sistema permite realizar perguntas sobre o conteúdo de um **PDF**, utilizando embeddings e busca vetorial para recuperar os trechos mais relevantes do documento antes de enviar a pergunta para a LLM.

A interação com o usuário acontece através de um **chat no terminal (CLI)**.

---

# 🧠 Arquitetura da Solução

Fluxo de funcionamento:

```
PDF
 ↓
Chunking (1000 caracteres / overlap 150)
 ↓
Embeddings (OpenAI)
 ↓
Armazenamento no PostgreSQL + pgvector
 ↓
Busca vetorial (k=10)
 ↓
Construção do prompt com contexto
 ↓
LLM gera resposta
 ↓
Resposta exibida no terminal
```

---

# 📂 Estrutura do Projeto

```
.
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── document.pdf
│
├── src/
│   ├── ingest.py
│   ├── search.py
│   └── chat.py
│
└── README.md
```

---

# ⚙️ Tecnologias Utilizadas

* Python
* LangChain
* OpenAI API
* PostgreSQL
* pgvector
* Docker
* dotenv

---

# 🚀 Como Executar o Projeto

## 1. Clonar o repositório

```
git clone <repo>
cd <repo>
```

---

## 2. Criar e ativar ambiente virtual

Windows:

```
python -m venv venv
.\venv\Scripts\activate
```

Linux / Mac:

```
python -m venv venv
source venv/bin/activate
```

---

## 3. Instalar dependências

```
pip install -r requirements.txt
```

---

## 4. Configurar variáveis de ambiente

Copie o arquivo `.env.example`:

```
cp .env.example .env
```

Edite o arquivo `.env` e adicione sua chave da OpenAI:

```
OPENAI_API_KEY=your_api_key
PGVECTOR_URL=postgresql+psycopg://postgres:postgres@localhost:5432/rag
PGVECTOR_COLLECTION=gpt5_collection
PDF_PATH=document.pdf
```

---

## 5. Subir o banco de dados

```
docker compose up -d
```

Isso iniciará o PostgreSQL com suporte ao **pgvector**.

---

## 6. Ingerir o PDF

Execute o script de ingestão:

```
python src/ingest.py
```

Este script realiza:

* leitura do PDF
* divisão em chunks de **1000 caracteres com overlap de 150**
* geração de **embeddings**
* armazenamento no banco **PostgreSQL com pgvector**

---

## 7. Iniciar o chat

```
python src/chat.py
```

O terminal iniciará um chat interativo.

Exemplo:

```
Chat iniciado. Digite 'sair' para encerrar.

Pergunta: Qual é o tema do documento?
Resposta: ...
```

---

# 🔎 Regras de Resposta

A LLM responde **exclusivamente com base no conteúdo recuperado do documento**.

Caso a informação não esteja no contexto recuperado, a resposta será:

```
Não tenho informações necessárias para responder sua pergunta.
```

Isso evita **alucinações da LLM**.

---

# 📊 Estratégia de Recuperação

* Busca vetorial utilizando **pgvector**
* **Top 10 resultados mais relevantes (k=10)**
* Contexto concatenado enviado ao prompt da LLM

---

# 🎯 Objetivo do Projeto

Demonstrar a implementação de um sistema de **perguntas e respostas baseado em documentos** utilizando técnicas modernas de **IA generativa e busca vetorial**.

---

# 👨‍💻 Vinicius Fornielle

Projeto desenvolvido como parte do desafio do **MBA em Engenharia de Software com IA**.
