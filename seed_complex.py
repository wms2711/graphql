from data import save_books

books = [
    # Robert C. Martin (5 books)
    {"id": "1", "title": "Clean Code", "author": "Robert C. Martin", "year": 2008},
    {"id": "2", "title": "Clean Architecture", "author": "Robert C. Martin", "year": 2017},
    {"id": "3", "title": "Clean Coder", "author": "Robert C. Martin", "year": 2011},
    {"id": "4", "title": "Clean Agile", "author": "Robert C. Martin", "year": 2019},
    {"id": "5", "title": "The Clean Coder", "author": "Robert C. Martin", "year": 2011},

    # Andrew Hunt (4 books)
    {"id": "6", "title": "The Pragmatic Programmer", "author": "Andrew Hunt", "year": 1999},
    {"id": "7", "title": "Pragmatic Thinking and Learning", "author": "Andrew Hunt", "year": 2008},
    {"id": "8", "title": "Pragmatic Unit Testing", "author": "Andrew Hunt", "year": 2007},
    {"id": "9", "title": "Pragmatic Project Automation", "author": "Andrew Hunt", "year": 2004},

    # Kent Beck (3 books)
    {"id": "10", "title": "Extreme Programming Explained", "author": "Kent Beck", "year": 1999},
    {"id": "11", "title": "Test-Driven Development", "author": "Kent Beck", "year": 2002},
    {"id": "12", "title": "Implementation Patterns", "author": "Kent Beck", "year": 2007},

    # Martin Fowler (4 books)
    {"id": "13", "title": "Refactoring", "author": "Martin Fowler", "year": 1999},
    {"id": "14", "title": "Patterns of Enterprise Application Architecture", "author": "Martin Fowler", "year": 2002},
    {"id": "15", "title": "Domain-Specific Languages", "author": "Martin Fowler", "year": 2010},
    {"id": "16", "title": "NoSQL Distilled", "author": "Martin Fowler", "year": 2012},

    # Eric Evans (4 books)
    {"id": "17", "title": "Domain-Driven Design", "author": "Eric Evans", "year": 2003},
    {"id": "18", "title": "Domain-Driven Design Distilled", "author": "Eric Evans", "year": 2016},
    {"id": "19", "title": "Tackling Complexity in the Heart of Software", "author": "Eric Evans", "year": 2004},
    {"id": "20", "title": "DDD Reference", "author": "Eric Evans", "year": 2015},
]

save_books(books)
print(f"Seeded {len(books)} books across 5 authors")