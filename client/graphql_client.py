# client/graphql_client.py
"""
GraphQL API Client for Books Management

Client functions to interact with the GraphQL API server.
Demonstrates GraphQL's flexible query language where clients can:
- Request exactly the fields they need (avoiding over-fetching)
- Perform nested queries in a single request
- Use variables for dynamic queries

Unlike REST, GraphQL uses a single endpoint (/graphql) for all operations,
with the query structure determining what data is returned.
"""

import requests


def add_book(title, author, year):
    """
    Add a new book via GraphQL mutation.
    
    Uses a mutation operation with variables for type safety.
    The client specifies which fields to return (id, title, author, year).
    Could request fewer fields if needed, e.g., just { id title }.
    
    Args:
        title: Book title (string)
        author: Book author name (string)
        year: Publication year (integer)
        
    Returns:
        JSON response dict with 'data' key containing the mutation result
        Example: {"data": {"addBook": {"id": "...", "title": "...", ...}}}
    """
    query = """
    mutation AddBook($title: String!, $author: String!, $year: Int!) {
      addBook(title: $title, author: $author, year: $year) {
        id
        title
        author
        year
      }
    }
    """
    variables = {"title": title, "author": author, "year": year}
    return requests.post(
        "http://localhost:8000/graphql",
        json={"query": query, "variables": variables}
    ).json()


def list_books():
    """
    Retrieve all books via GraphQL query.
    
    Requests specific fields (id, title, author, year).
    GraphQL advantage: Could modify this to request only needed fields,
    e.g., just { books { title author } } to reduce payload size.
    
    Returns:
        JSON response dict with 'data' key containing the query result
        Example: {"data": {"books": [{"id": "...", "title": "...", ...}, ...]}}
    """
    query = """
    query {
      books {
        id
        title
        author
        year
      }
    }
    """
    return requests.post(
        "http://localhost:8000/graphql",
        json={"query": query}
    ).json()