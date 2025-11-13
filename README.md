# GraphQL vs REST Performance Comparison

A simple demonstration project comparing GraphQL and REST API performance for book management operations.

## Overview

This project implements identical book management functionality using both **GraphQL** and **REST** architectures, allowing you to compare:
- Response times (latency)
- Data transfer sizes
- Number of HTTP requests needed
- API complexity for nested queries

## Project Structure

```
├── graphql_server.py      # GraphQL API server (port 8000)
├── rest_server.py         # REST API server (port 5000)
├── schema.graphql         # GraphQL schema definition
├── data.py                # Shared data persistence layer
├── books.json             # Book data storage
├── client/
│   ├── benchmark.py           # Simple operations benchmark
│   ├── benchmark_complex.py   # Complex nested query benchmark
│   ├── graphql_client.py      # GraphQL client functions
│   └── rest_client.py         # REST client functions
```

## Features

### REST API Endpoints
- `GET /books` - List all books
- `GET /books/<id>` - Get a specific book
- `POST /books` - Add a new book

### GraphQL API
- Query individual books or lists
- Nested queries (book → author → related books)
- Field selection (request only needed fields)
- Mutations for adding books

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Seed Database

```bash
python seed.py
```

This creates `books.json` with sample book data.

### 3. Start Both Servers

**Terminal 1 - REST Server:**
```bash
python rest_server.py
```
Running on http://localhost:5000

**Terminal 2 - GraphQL Server:**
```bash
python graphql_server.py
```
Running on http://localhost:8000

### 4. Run Benchmarks

**Simple Operations Benchmark:**
```bash
python client/benchmark.py
```

Tests basic operations:
- Adding a book
- Listing all books

**Complex Query Benchmark:**
```bash
python client/benchmark_complex.py
```

Tests nested queries:
- Fetch a book → its author → author's other books → those books' authors
- **REST**: Requires 5-7 separate HTTP requests (N+1 problem)
- **GraphQL**: Single request with nested query

## Benchmark Results

### Simple Operations
Both GraphQL and REST perform similarly for basic CRUD operations. GraphQL's query syntax is more verbose, but allows field selection.

### Complex Nested Queries
GraphQL significantly outperforms REST when fetching related data:
- **GraphQL**: 1 HTTP request
- **REST**: Multiple sequential requests (network latency adds up)

The performance difference becomes more pronounced with:
- Higher network latency
- Deeper nesting levels
- More related entities

## Key Differences

### REST
✅ Simple for basic CRUD  
✅ Smaller request payloads for simple operations  
❌ Over-fetching (returns all fields)  
❌ Multiple requests for related data (N+1 problem)  
❌ No field selection  

### GraphQL
✅ Single request for complex nested data  
✅ Field selection (request only what you need)  
✅ Strongly typed schema  
✅ Avoids over-fetching and under-fetching  
❌ More verbose query syntax  
❌ Single endpoint (harder to cache at HTTP level)  

## Testing Manually

### GraphQL Playground
Visit http://localhost:8000 in your browser to access the interactive GraphQL playground.

Example query:
```graphql
{
  book(id: "1") {
    title
    author
    authorObj {
      name
      books(first: 3) {
        title
        year
      }
    }
  }
}
```

### REST with curl
```bash
# List all books
curl http://localhost:5000/books

# Get specific book
curl http://localhost:5000/books/1

# Add a book
curl -X POST http://localhost:5000/books \
  -H "Content-Type: application/json" \
  -d '{"title":"New Book","author":"Author Name","year":2024}'
```

## Requirements

- Python 3.7+
- Flask (REST server)
- Ariadne (GraphQL server)
- Uvicorn (ASGI server)
- Requests (HTTP client)

See `requirements.txt` for complete list.

## Notes

- The simple benchmark (`benchmark.py`) shows that GraphQL and REST perform similarly for basic operations
- The complex benchmark (`benchmark_complex.py`) demonstrates GraphQL's strength in handling nested, related data
- This is a simplified example for educational purposes; production systems would include authentication, error handling, pagination, etc.

## License

MIT
