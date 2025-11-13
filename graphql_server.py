"""
GraphQL API Server for Books Management

This server implements a GraphQL API using Ariadne, providing flexible querying
capabilities for book data. Unlike REST, clients can request exactly the fields
they need and traverse relationships in a single query.

Key Features:
    - Query individual books or lists of books
    - Nested queries (e.g., book -> authorObj -> books)
    - Field selection (request only needed fields)
    - Add new books via mutations
    
Schema is defined in schema.graphql and resolvers are implemented here.
Data is persisted using load_books() and save_books() from data.py.
"""

from ariadne import QueryType, MutationType, ObjectType, make_executable_schema, load_schema_from_path, gql
from ariadne.asgi import GraphQL
from data import load_books, save_books
import uuid

# Load GraphQL schema definition from external file
type_defs = gql(open("schema.graphql").read())

# Initialize type resolvers
query = QueryType()          # For Query type (read operations)
mutation = MutationType()    # For Mutation type (write operations)
book = ObjectType("Book")    # For Book type (custom field resolvers)
author = ObjectType("Author")  # For Author type (custom field resolvers)

# === Book.authorObj resolver ===
@book.field("authorObj")
def resolve_book_author_obj(book_obj, info):
    """
    Resolve the authorObj field on Book type.
    
    This demonstrates GraphQL's ability to traverse relationships.
    When a client queries book { authorObj { name books { ... } } },
    this resolver creates an Author object that can be further queried.
    
    Args:
        book_obj: The parent Book object being resolved
        info: GraphQL execution context
        
    Returns:
        Author object dict with name field
    """
    return {"name": book_obj["author"]}

# === Query Resolvers ===
@query.field("books")
def resolve_books(*_):
    """
    Resolve Query.books - returns all books in the collection.
    
    GraphQL allows clients to specify which fields to return:
        { books { id title } }          # Only ID and title
        { books { title author year } } # All fields except ID
        
    Returns:
        List of all book objects
    """
    return load_books()

@query.field("book")
def resolve_book(*_, id: str):
    """
    Resolve Query.book - returns a single book by ID.
    
    Example query:
        { book(id: "123") { title author } }
    
    Args:
        id: UUID string of the book to retrieve
        
    Returns:
        Book object if found, None otherwise
    """
    return next((b for b in load_books() if b["id"] == id), None)

@query.field("author")
def resolve_author(*_, name: str):
    """
    Resolve Query.author - returns an Author object by name.
    
    This is the entry point for nested author queries:
        { author(name: "Tolkien") { books(first: 5) { title } } }
    
    Args:
        name: Author name to query
        
    Returns:
        Author object dict with name field
    """
    return {"name": name}

# === Author.books resolver ===
@author.field("books")
def resolve_author_books(author, info, first: int):
    """
    Resolve the books field on Author type.
    
    This demonstrates GraphQL's nested query capability and pagination.
    Clients can query: { author(name: "Tolkien") { books(first: 3) { title } } }
    
    Args:
        author: Parent Author object being resolved
        info: GraphQL execution context
        first: Maximum number of books to return (pagination limit)
        
    Returns:
        List of Book objects authored by this author, limited to 'first' items
    """
    books = load_books()
    return [b for b in books if b["author"] == author["name"]][:first]

# === Mutation Resolvers ===
@mutation.field("addBook")
def resolve_add_book(*_, title: str, author: str, year: int):
    """
    Resolve Mutation.addBook - creates a new book.
    
    Example mutation:
        mutation {
          addBook(title: "The Hobbit", author: "Tolkien", year: 1937) {
            id
            title
          }
        }
    
    Args:
        title: Book title
        author: Book author name
        year: Publication year
        
    Returns:
        The newly created Book object with auto-generated ID
    """
    books = load_books()
    
    # Create new book with auto-generated UUID
    book = {
        "id": str(uuid.uuid4()),
        "title": title,
        "author": author,
        "year": year
    }
    
    # Persist the new book
    books.append(book)
    save_books(books)
    
    return book

# Build executable schema by binding resolvers to type definitions
schema = make_executable_schema(type_defs, [query, mutation, book, author])

# Create ASGI application with debug mode enabled for development
app = GraphQL(schema, debug=True)

if __name__ == "__main__":
    import uvicorn
    print("GraphQL server running at http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)