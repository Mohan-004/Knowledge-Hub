# Knowledge Hub

A command-line personal knowledge management system built in Python, evolving progressively into a full backend application.

## Current Features (V5)

- Create, view, update, and delete notes
- Organize notes using titles, categories, and multiline content
- Modular architecture separating CLI, business logic, and persistence
- SQLite relational database persistence
- Automatically generated note IDs using SQLite
- Partial note updates — unchanged fields are preserved
- Automated regression tests using `unittest`

## Project Structure

main.py → CLI interaction  
knowledge_hub.py → Core application/business logic  
sqlite_storage.py → SQLite persistence layer  
test_hub.py → Automated tests  
knowledge_hub.db → Local runtime database (ignored by Git)

## Tech Stack

- Python 3
- Object-Oriented Programming
- SQLite
- SQL
- Python `sqlite3`
- `unittest`
- Git / GitHub

## How to Run

```bash
python main.py
```

## Version History

- **V1** — Basic CLI note-taking application
- **V2** — Modularization: separated CLI, business logic, and storage
- **V3** — JSON persistence: notes survive application restarts
- **V4** — Automated test suite for core functionality
- **V5** — Migrated persistence from JSON to SQLite and completed CRUD operations

## Roadmap

- **V6** — Search, filtering, and application improvements
- **V7+** — REST API with FastAPI
- PostgreSQL and multi-user support
- Authentication and authorization
- Web frontend
- Semantic search using embeddings
- AI-assisted knowledge retrieval

## What I Learned

- Migrating an application from file-based JSON persistence to a relational database
- Designing SQLite tables with primary keys, constraints, and auto-incrementing IDs
- Writing parameterized SQL queries for CRUD operations
- Using database connections, commits, cursors, and generated row IDs
- Separating persistence logic from application logic
- Preserving application behavior while replacing the underlying storage implementation
- Updating regression tests after an architectural change
- Managing feature branches and resolving Git workflow issues
