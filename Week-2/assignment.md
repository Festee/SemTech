# University Semantic Knowledge Graph

## Part 1 - Identify Classes

| Class | Subclass of |
|---|---|
| Person | - |
| Student | Person |
| Professor | Person |
| Course | - |
| Faculty | - |
| Department | - |
| Exam | - |

### Class Hierarchy

- Person
  - Student
  - Professor
- Course
- Faculty
- Department
- Exam

## Part 2 - Define Properties

| Property | Domain | Range |
|---|---|---|
| hasName | Person | xsd:string |
| enrolledIn | Student | Course |
| teaches | Professor | Course |
| belongsToDepartment | Course | Department |
| belongsToFaculty | Department | Faculty |
| hasExam | Course | Exam |
| hasExamDate | Exam | xsd:date |

## Part 3 - Create RDF Triples

| Subject | Predicate | Object |
|---|---|---|
| Student1 | rdf:type | Student |
| Student1 | hasName | Ardi |
| Student1 | enrolledIn | SemanticWeb |
| Professor1 | rdf:type | Professor |
| Professor1 | hasName | Blerim |
| Professor1 | teaches | SemanticWeb |
| SemanticWeb | rdf:type | Course |
| SemanticWeb | belongsToDepartment | CSDepartment |
| CSDepartment | rdf:type | Department |
| CSDepartment | belongsToFaculty | CSFaculty |
| CSFaculty | rdf:type | Faculty |
| SemanticWeb | hasExam | Exam1 |
| Exam1 | rdf:type | Exam |
| Exam1 | hasExamDate | 2027-01-20 |

## Part 4 - Write RDFS Model

The RDFS model is defined in [university.ttl](university.ttl).