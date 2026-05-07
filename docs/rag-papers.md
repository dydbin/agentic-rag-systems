# RAG Papers And Techniques

Track implementation ideas here.

## Agentic-RAG First Path

- Minimal Agentic-RAG: analyze the query, retrieve evidence, evaluate context,
  optionally rewrite and retrieve again, generate a grounded answer, then verify
  citations.

## Advanced Retrieval

- RAG-Fusion: create multiple query variants and combine rankings with
  reciprocal rank fusion.
- HyDE: generate a hypothetical document, embed it, then retrieve real
  documents.
- CRAG-inspired: evaluate retrieved context quality and correct poor retrieval.
- Self-RAG-inspired: decide whether retrieval is needed and critique generated
  answers.
- RAPTOR-inspired: build hierarchical summaries for long documents.
- GraphRAG-inspired: extract entities and relationships, then combine vector
  search with graph expansion.
