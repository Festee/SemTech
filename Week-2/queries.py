from pathlib import Path
from rdflib import Graph

# Task 1 - Load dataset
g = Graph()
g.parse(Path(__file__).parent / "books.ttl", format="turtle")

print("Task 1 - Dataset loaded successfully")
print("Total triples:", len(g))

prefixes = """
PREFIX ex: <http://example.org/>
PREFIX foaf: <http://xmlns.com/foaf/0.1/>
PREFIX schema: <http://schema.org/>
"""

# Task 2 - Tech books with author names
q2 = """
SELECT ?title ?authorName
WHERE {
    ?book a ex:Book ;
          ex:title ?title ;
          ex:genre ex:Tech ;
          ex:author ?author .
    ?author foaf:name ?authorName .
}
ORDER BY ?title
"""

print("\nTask 2 - Tech books")

for row in g.query(prefixes + q2):
    print(row.title, "-", row.authorName)


# Task 3 - Authors with no book before 2000
q3 = """
SELECT DISTINCT ?authorName
WHERE {
    ?book ex:author ?author .
    ?author foaf:name ?authorName .

    FILTER NOT EXISTS {
        ?oldBook ex:author ?author ;
                 ex:year ?year .
        FILTER (?year < 2000)
    }
}
"""

print("\nTask 3 - Authors with no book before 2000")

for row in g.query(prefixes + q3):
    print(row.authorName)


# Task 4 - Count books per genre
q4 = """
SELECT ?genre (COUNT(?book) AS ?n)
WHERE {
    ?book a ex:Book ;
          ex:genre ?genre .
}
GROUP BY ?genre
ORDER BY ?genre
"""

print("\nTask 4 - Books per genre")

for row in g.query(prefixes + q4):
    print(g.qname(row.genre), "-", row.n)


# Task 5 - CONSTRUCT schema:author triples
q5 = """
CONSTRUCT {
    ?book schema:author ?author .
}
WHERE {
    ?book ex:author ?author .
}
"""

print("\nTask 5 - Constructed triples")

result = g.query(prefixes + q5)

for subject, predicate, obj in result.graph:
    print(subject, predicate, obj)


# Task 6 - Insert year for book2
q6 = """
INSERT DATA {
    ex:book2 ex:year 2024 .
}
"""

g.update(prefixes + q6)

print("\nTask 6 - Year inserted for book2")

for row in g.query(prefixes + q4):
    print(g.qname(row.genre), "-", row.n)