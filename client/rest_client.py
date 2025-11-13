"""
REST API Client for Books Management

Simple client functions to interact with the REST API server.
Demonstrates traditional REST API communication using HTTP methods
(GET, POST) on resource-based endpoints.

Note: With REST, the server determines what data is returned - clients
receive all fields even if they only need a subset.
"""

import requests

# Base URL for the REST API server
BASE = "http://localhost:5000"


def add_book(title, author, year):
    """
    Add a new book to the collection via REST API.
    
    Makes a POST request to /books endpoint with book data.
    The server will auto-generate an ID for the new book.
    
    Args:
        title: Book title (string)
        author: Book author name (string)
        year: Publication year (integer)
        
    Returns:
        requests.Response object containing the newly created book
        with all fields (id, title, author, year)
    """
    return requests.post(f"{BASE}/books", json={"title": title, "author": author, "year": year})


def list_books():
    """
    Retrieve all books from the collection via REST API.
    
    Makes a GET request to /books endpoint.
    Returns ALL fields for ALL books - no field selection available.
    
    Returns:
        requests.Response object containing JSON array of all books,
        each with all fields (id, title, author, year)
    """
    return requests.get(f"{BASE}/books")