from pathlib import Path
from rdflib import Graph, Namespace, RDF
from owlrl import DeductiveClosure, RDFS_Semantics

g = Graph()

# Load RDF/RDFS model
file_path = Path(__file__).parent / "university.ttl"
g.parse(file_path, format="turtle")

EX = Namespace("http://example.org/university#")

# Add examples from Part 5
g.add((EX.Arben, RDF.type, EX.Student))
g.add((EX.Ermira, EX.teaches, EX.SemanticTechnologies))
g.add((EX.Arben, EX.enrolledIn, EX.SemanticTechnologies))

# Save original triples
original_triples = set(g)

# Apply RDFS reasoning
DeductiveClosure(RDFS_Semantics).expand(g)

# Find newly inferred triples
inferred_triples = set(g) - original_triples

print("=== RDFS Reasoning Results ===\n")

examples = [
    ("Class Hierarchy", EX.Arben, EX.Person),
    ("Domain Inference", EX.Ermira, EX.Professor),
    ("Range Inference", EX.SemanticTechnologies, EX.Course),
    ("Additional Example 1", EX.Professor1, EX.Person),
    ("Additional Example 2", EX.Student1, EX.Person)
]

for title, subject, rdf_class in examples:
    result = (subject, RDF.type, rdf_class) in inferred_triples

    print(title)
    print(f"{g.qname(subject)} -> {g.qname(rdf_class)}")
    print(f"Inferred: {result}\n")