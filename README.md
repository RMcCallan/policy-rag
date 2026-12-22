# policy-rag

A question-answering tool over UK and EU AI policy documents, built to learn retrieval-augmented generation (RAG) hands-on and to measure how well it works.

**Status:** work in progress.

## Sources

| Document | Publisher | Licence |
|----------|-----------|---------|
| Artificial Intelligence Playbook for the UK Government | Government Digital Service | Open Government Licence v3.0 |
| AI Act overview | European Commission | CC BY 4.0 |

Full details, URLs and retrieval dates are in [SOURCES.md](SOURCES.md).

Two NHS England pages on AI and information governance are used locally but are not included in this repository, because their reuse terms have not yet been confirmed.

Some source sites block automated downloads, so those pages were copied by hand and reformatted as markdown.

## How it works

1. **Prepare:** source documents are saved as markdown in `data/`.
2. **Chunk:** `chunk.py` splits each document at its headings and breaks long sections into pieces of about 400 words, keeping the heading trail with each chunk.
3. **Embed and retrieve:** *(planned)*
4. **Answer:** *(planned)* Claude answers using only the retrieved text, cites the source section, and says when the answer isn't in the documents.

## Evaluation

*(planned)* A set of about 30 questions with known answers, including some the documents cannot answer, scoring retrieval and answer correctness separately.

| Experiment | Retrieval hit rate | Answer correct |
|------------|--------------------|----------------|
| *(to come)* | | |


## Run it yourself

Requires Python 3.12, [uv](https://docs.astral.sh/uv/) and an Anthropic API key.

```powershell
git clone https://github.com/RMcCallan/policy-rag.git
cd policy-rag
uv sync
```

Create a `.env` file in the project folder containing:

```
ANTHROPIC_API_KEY=your-key-here
```

Then run the chunking step:

```powershell
uv run chunk.py
```

## Licences and attribution

Contains public sector information licensed under the Open Government Licence v3.0.

Includes content © European Union, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Content was excerpted and reformatted as markdown.