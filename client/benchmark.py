"""
Performance Benchmark: GraphQL vs REST

This script compares the performance of GraphQL and REST APIs for basic operations.
Measures both latency (response time) and data transfer size (request + response).

Operations Tested:
    1. Add Book - Creating a new book record
    2. List Books - Retrieving all books in the collection

Metrics:
    - Latency: Time in milliseconds to complete the request
    - Size: Total bytes transferred (request payload + response payload)

Note: This benchmark tests simple CRUD operations where both approaches perform
similarly. GraphQL's real advantages (field selection, nested queries, avoiding
multiple round-trips) are not demonstrated here.

Usage:
    Ensure both servers are running:
    - REST server: python rest_server.py (port 5000)
    - GraphQL server: python graphql_server.py (port 8000)
    
    Then run: python client/benchmark.py
"""

import time
import json
import requests
from graphql_client import add_book as gql_add, list_books as gql_list
from rest_client import add_book as rest_add, list_books as rest_list


# === GraphQL: Add Book ===
def measure_graphql_add():
    """
    Measure GraphQL mutation performance for adding a book.
    
    GraphQL requires more verbose request (query string + variables),
    but allows client to specify exactly which fields to return.
    
    Returns:
        Tuple of (latency_ms, total_bytes)
    """
    query = """
    mutation AddBook($title: String!, $author: String!, $year: Int!) {
      addBook(title: $title, author: $author, year: $year) {
        id title author year
      }
    }
    """
    variables = {"title": "GraphQL in Action", "author": "Sam Newman", "year": 2021}
    body = {"query": query, "variables": variables}
    body_json = json.dumps(body)

    start = time.perf_counter()
    r = requests.post("http://localhost:8000/graphql", json=body)
    elapsed = (time.perf_counter() - start) * 1000

    req_size = len(body_json.encode('utf-8'))
    resp_size = len(r.content)
    return elapsed, req_size + resp_size


# === REST: Add Book ===
def measure_rest_add():
    """
    Measure REST API performance for adding a book.
    
    REST uses simpler request (just JSON payload to /books endpoint),
    but server determines what fields are returned.
    
    Returns:
        Tuple of (latency_ms, total_bytes)
    """
    payload = {"title": "REST in Action", "author": "Jim Webber", "year": 2021}
    payload_json = json.dumps(payload)

    start = time.perf_counter()
    r = rest_add("REST in Action", "Jim Webber", 2021)
    elapsed = (time.perf_counter() - start) * 1000

    req_size = len(payload_json.encode('utf-8'))
    resp_size = len(r.content)
    return elapsed, req_size + resp_size


# === GraphQL: List Books ===
def measure_graphql_list():
    """
    Measure GraphQL query performance for listing all books.
    
    Client requests all fields (id, title, author, year).
    Could reduce payload by requesting fewer fields, e.g., { books { title } }
    
    Returns:
        Tuple of (latency_ms, total_bytes)
    """
    query = "{ books { id title author year } }"
    body = {"query": query}
    body_json = json.dumps(body)

    start = time.perf_counter()
    r = requests.post("http://localhost:8000/graphql", json=body)
    elapsed = (time.perf_counter() - start) * 1000

    req_size = len(body_json.encode('utf-8'))
    resp_size = len(r.content)
    return elapsed, req_size + resp_size


# === REST: List Books ===
def measure_rest_list():
    """
    Measure REST API performance for listing all books.
    
    Simple GET request to /books endpoint.
    Returns all fields for all books - no field selection possible.
    
    Returns:
        Tuple of (latency_ms, total_bytes)
    """
    start = time.perf_counter()
    r = rest_list()
    elapsed = (time.perf_counter() - start) * 1000

    req_size = len(str(r.request.url).encode('utf-8')) + len(r.request.body or b"")
    resp_size = len(r.content)
    return elapsed, req_size + resp_size


# === Warm-up ===
def warmup():
    """
    Warm up both servers to ensure fair benchmarking.
    
    Initial requests may be slower due to cold start, caching, etc.
    This function makes throwaway requests to stabilize performance.
    """
    print("Warming up servers...")
    try:
        measure_graphql_list()
        measure_rest_list()
    except:
        pass
    time.sleep(1)


# === Benchmark ===
def benchmark():
    """
    Run the benchmark suite and display results.
    
    Compares GraphQL vs REST for:
    1. Adding a book
    2. Listing books
    
    Displays latency, size, and comparative metrics.
    """
    warmup()

    print("\n=== Add Book ===")
    gql_lat, gql_sz = measure_graphql_add()
    rest_lat, rest_sz = measure_rest_add()
    print(f"GraphQL -> {gql_lat:.2f} ms, {gql_sz} bytes")
    print(f"REST    -> {rest_lat:.2f} ms, {rest_sz} bytes")
    print(f"Speedup: {rest_lat/gql_lat:.1f}x, Size ratio: {gql_sz/rest_sz:.1f}x (GraphQL/REST)")

    print("\n=== List Books (5 books) ===")
    gql_lat, gql_sz = measure_graphql_list()
    rest_lat, rest_sz = measure_rest_list()
    print(f"GraphQL -> {gql_lat:.2f} ms, {gql_sz} bytes")
    print(f"REST    -> {rest_lat:.2f} ms, {rest_sz} bytes")
    print(f"Speedup: {rest_lat/gql_lat:.1f}x, Size ratio: {gql_sz/rest_sz:.1f}x (GraphQL/REST)")


if __name__ == "__main__":
    benchmark()