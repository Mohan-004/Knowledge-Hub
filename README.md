# Knowledge Hub

A command-line personal knowledge management system built in Python, evolving progressively into a full backend application.

## Current Features (V4)

- Create, view, and delete notes with title, category, and content
- Modular architecture separating business logic from CLI and storage
- JSON-based persistence — notes survive application restarts
- Automated test suite using `unittest`

## Project Structure
main.py → CLI interaction
knowledge_hub.py → Core business logic (KnowledgeHub class)
storage.py → JSON persistence layer
test_hub.py → Unit tests

## Tech Stack

- Python 3
- OOP (Class-based design)
- JSON for persistence
- `unittest` for automated testing

## How to Run

```bash
python main.py
```

## Version History

- **V1** — Basic CLI note-taking application
- **V2** — Modularization: separated CLI, business logic, and storage
- **V3** — JSON persistence: notes now survive restarts
- **V4** — Automated test suite for core functionality

## Roadmap

- **V5** — SQLite relational database storage
- **V6+** — REST API with FastAPI, PostgreSQL, authentication, and eventually semantic search using embeddings

## What I Learned

- Separation of concerns in application architecture
- Persistent storage design (JSON → moving to SQL)
- Writing meaningful unit tests with proper isolation (`setUp`/`tearDown`)
- Git branching workflow for feature-based development
