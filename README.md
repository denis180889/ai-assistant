# AI Assistant

Ask questions about a folder of PDF documents and get answers based on their content.

This is a small RAG (retrieval-augmented generation) project, split into short scripts so that each step is easy to follow. The PDFs in `data/` are sample HR and finance policies of a fictional company, Acme Corp.

```
$ uv run ask.py
Kate: Hello! I'm Kate, your HR assistant. How can I help you?
You: How many vacation days do I get after 4 years?
Kate: You get 26 working days of vacation per year.
```

The assistant is called Kate. She answers in English and says she doesn't know when the documents don't contain the answer. You can change her instructions in `SYSTEM_PROMPT` in `ask.py`.

## How it works

```
Once:            PDFs -> chunks -> embeddings -> Postgres        (ingest.py)
Every question:  question -> embedding -> 5 closest chunks -> answer   (ask.py)
```

| Part | Tool |
|---|---|
| Database | Postgres 18 with [pgvector](https://github.com/pgvector/pgvector), in Docker |
| Database access | SQLAlchemy and psycopg |
| Reading PDFs | pypdf |
| Calling the models | LangChain (`langchain-google-genai`) |
| Embeddings | Gemini `gemini-embedding-2`, 768 dimensions |
| Answers | Gemini `gemini-3.5-flash-lite` |

## Setup

You need [uv](https://docs.astral.sh/uv/), [Docker](https://www.docker.com/products/docker-desktop/) and a [Gemini API key](https://aistudio.google.com/apikey). uv installs the right Python version for you.

1. Install the Python packages:

   ```bash
   uv sync
   ```

2. Create your settings file, then set `POSTGRES_PASSWORD` and `GEMINI_API_KEY` in it. Use only letters and numbers in the password.

   ```bash
   cp .env.example .env
   ```

3. Start the database:

   ```bash
   docker compose up -d --wait
   ```

4. Turn on pgvector, create the table and load the PDFs:

   ```bash
   uv run db.py
   uv run models.py
   uv run ingest.py
   ```

## Usage

Ask a question:

```bash
uv run ask.py
```

See which chunks the search finds, without generating an answer:

```bash
uv run search.py
```

To use your own documents, put the PDFs in `data/` and run `uv run ingest.py` again. It replaces everything in the table. File names need a prefix followed by an underscore, such as `01_vacation_policy.pdf`, because the title is taken from the part after it.

> **Privacy:** on the Gemini free tier, Google can use the content you send to improve its products. Don't use it with confidential documents.

## Project files

| File | Purpose |
|---|---|
| `db.py` | Connects to Postgres; run it to turn on pgvector |
| `models.py` | Defines the `chunks` table; run it to create the table |
| `pdf_chunks.py` | Reads the PDFs and splits them into overlapping chunks |
| `embeddings.py` | Creates embeddings for documents and questions |
| `ingest.py` | Embeds every chunk and saves it in Postgres |
| `search.py` | Finds the chunks closest in meaning to a question |
| `ask.py` | Answers a question using the chunks found |

## Troubleshooting

- **`503 UNAVAILABLE`**: the Gemini model is overloaded. Try again later, or change the `model` in `ask.py`.
- **`429`**: you have reached the free tier's rate limit. Wait a minute and try again.
- **Connection refused**: the database isn't running. Start it with `docker compose up -d --wait`.
- **Password authentication failed**: Postgres saves the password when the database is first created, so changing it in `.env` later has no effect. `docker compose down -v` deletes the database and all its data, after which you can repeat setup from step 3.
