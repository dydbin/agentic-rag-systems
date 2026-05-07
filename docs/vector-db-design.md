# Custom Vector DB Design

The custom vector DB is not intended to replace Qdrant. It exists to learn
vector search internals and benchmark against a real vector database.

## Features

- collection creation
- point upsert
- cosine similarity search
- dot product search
- metadata filtering
- `.npy` vector persistence
- `.jsonl` metadata persistence
- FastAPI endpoints

## Storage

```text
storage/
  collections/
    my_collection/
      config.json
      vectors.npy
      metadata.jsonl
```

