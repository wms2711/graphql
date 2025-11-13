"""
REST API Server for Books Management

This Flask-based REST API provides endpoints for managing a book collection.
It demonstrates traditional REST architecture with resource-based URLs and HTTP methods.

Endpoints:
    GET  /books          - Retrieve all books
    GET  /books/<id>     - Retrieve a specific book by ID
    POST /books          - Add a new book

Data is persisted using the load_books() and save_books() functions from data.py.
"""

from flask import Flask, request, jsonify
from data import load_books, save_books
import uuid

app = Flask(__name__)


@app.route("/books", methods=["GET"])
def list_books():
    """
    List all books in the collection.
    
    Returns:
        JSON array of all book objects, each containing:
        - id: unique identifier (UUID)
        - title: book title
        - author: book author
        - year: publication year
    """
    return jsonify(load_books())


@app.route("/books/<book_id>", methods=["GET"])
def get_book(book_id):
    """
    Retrieve a single book by its ID.
    
    Args:
        book_id: UUID string identifying the book
        
    Returns:
        JSON object of the book if found, or 404 if not found
    """
    book = next((b for b in load_books() if b["id"] == book_id), None)
    return jsonify(book) if book else ("", 404)


@app.route("/books", methods=["POST"])
def add_book():
    """
    Add a new book to the collection.
    
    Expects JSON payload with:
        - title: string
        - author: string
        - year: integer
        
    Returns:
        JSON object of the newly created book with auto-generated ID (201 Created)
    """
    data = request.get_json()
    books = load_books()
    
    # Create new book with auto-generated UUID
    book = {
        "id": str(uuid.uuid4()),
        "title": data["title"],
        "author": data["author"],
        "year": data["year"]
    }
    
    # Persist the new book
    books.append(book)
    save_books(books)
    
    return jsonify(book), 201


if __name__ == "__main__":
    print("REST server running at http://localhost:5000")
    app.run(host="0.0.0.0", port=5000)