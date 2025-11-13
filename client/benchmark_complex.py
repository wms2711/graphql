"""
Complex Query Benchmark: GraphQL vs REST

This benchmark demonstrates GraphQL's key advantage: fetching nested, related data
in a SINGLE request vs multiple round-trips with REST.

Scenario:
    Fetch a book, then its author's other books, then those books' authors.
    
    REST approach:
        1. GET /books/1 (get main book)
        2. GET /books (get all books to filter by author)
        3-5. GET /books/{id} for each related book (3 calls)
        Total: 5-7 HTTP requests with network latency for each
        
    GraphQL approach:
        1. POST /graphql with nested query
        Total: 1 HTTP request, server resolves all relationships
        
This demonstrates the "N+1 problem" that REST suffers from when fetching
related data, where GraphQL shines by allowing nested queries.

Usage:
    Ensure both servers are running:
    - REST server: python rest_server.py (port 5000)
    - GraphQL server: python graphql_server.py (port 8000)
    
    Then run: python client/benchmark_complex.py
"""

import time
import json
import requests
from typing import List, Dict

BASE_REST = "http://localhost:5000"
BASE_GQL  = "http://localhost:8000/graphql"


# ------------------------------------------------------------------
# REST: Multiple separate HTTP calls (N+1 problem)
# ------------------------------------------------------------------
def measure_rest_complex():
    """
    Measure REST API performance for complex nested query.
    
    This requires multiple sequential HTTP requests:
    1. Fetch the main book by ID
    2. Fetch all books to find related ones by the same author
    3-N. Fetch details for each related book individually
    
    Each request incurs network latency, making this approach slower
    for complex, nested data requirements.
    
    Returns:
        Tuple of (latency_ms, total_bytes, related_books_count)
    """
    start = time.perf_counter()

    # 1. Get main book
    r1 = requests.get(f"{BASE_REST}/books/1")
    main = r1.json()
    author_name = main["author"]

    # 2. Get all books to filter by author
    r2 = requests.get(f"{BASE_REST}/books")
    all_books = r2.json()

    # 3. Find 3 related books by the same author
    related = [b for b in all_books if b["author"] == author_name and b["id"] != "1"][:3]

    # 4–6. Fetch each related book individually (N+1 problem!)
    related_details = []
    for rel in related:
        r = requests.get(f"{BASE_REST}/books/{rel['id']}")
        related_details.append(r.json())

    total_ms = (time.perf_counter() - start) * 1000

    # Calculate total bytes transferred across all requests
    def _size(r: requests.Response):
        url = str(r.request.url).encode()
        body = r.request.body or b""
        return len(url) + len(body) + len(r.content)

    total_bytes = (
        _size(r1) + _size(r2) +
        sum(_size(requests.get(f"{BASE_REST}/books/{rel['id']}")) for rel in related)
    )
    return total_ms, total_bytes, len(related)


# ------------------------------------------------------------------
# GraphQL: ONE request with deeply nested query
# ------------------------------------------------------------------
def measure_graphql_complex():
    """
    Measure GraphQL performance for complex nested query.
    
    This sends a SINGLE request that traverses relationships:
    - Get book by ID
    - Navigate to its author object
    - Get that author's books (first 3)
    - For each of those books, get their author
    
    The entire nested structure is resolved server-side in one round-trip,
    avoiding the N+1 problem that plagues REST APIs.
    
    Returns:
        Tuple of (latency_ms, total_bytes)
    """
    query = """
    query {
    book(id: "1") {
        title
        authorObj {
        name
        books(first: 3) {
            title
            year
            authorObj {
            name
            }
        }
        }
    }
    }
    """
    body = {"query": query}
    body_json = json.dumps(body)

    start = time.perf_counter()
    r = requests.post(BASE_GQL, json=body)
    r.raise_for_status()
    elapsed = (time.perf_counter() - start) * 1000

    req_size = len(body_json.encode("utf-8"))
    resp_size = len(r.content)
    return elapsed, req_size + resp_size


# ------------------------------------------------------------------
# Warm-up & Run
# ------------------------------------------------------------------
def warmup():
    """
    Warm up both servers to ensure fair benchmarking.
    Makes throwaway requests to stabilize performance.
    """
    print("Warming up complex benchmark...")
    try:
        requests.get(f"{BASE_REST}/books")
        requests.post(BASE_GQL, json={"query": "{ books { id } }"})
    except:
        pass
    time.sleep(1)


def run():
    """
    Execute the complex query benchmark and display results.
    
    This shows GraphQL's advantage when dealing with nested relationships:
    - GraphQL: 1 HTTP request
    - REST: Multiple sequential requests (N+1 problem)
    
    The performance difference becomes more pronounced with:
    - Higher network latency
    - Deeper nesting levels
    - More related entities
    """
    warmup()
    print("\n=== COMPLEX QUERY: Book → Author → 3 Books → Their Authors ===")
    gql_ms, gql_bytes = measure_graphql_complex()
    rest_ms, rest_bytes, rel_count = measure_rest_complex()

    print(f"GraphQL (1 call) -> {gql_ms:.2f} ms, {gql_bytes} bytes")
    print(f"REST (7 calls)   -> {rest_ms:.2f} ms, {rest_bytes} bytes, {rel_count} related")
    print(f"Speedup: {rest_ms/gql_ms:.1f}x, Size ratio: {gql_bytes/rest_bytes:.1f}x")


if __name__ == "__main__":
    run()