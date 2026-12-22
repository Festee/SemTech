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

## Part 5 - Reasoning and Knowledge Inference

### 1. Class Hierarchy

Nese Student eshte nenklase e Person dhe Arben eshte nje instance
e Student, atehere mund te konkludojme se Arben eshte gjithashtu
nje instance e Person.

Kjo ndodh sepse cdo instance e klases Student i perket
automatikisht edhe klases Person.

```turtle
ex:Student rdfs:subClassOf ex:Person .
ex:Arben rdf:type ex:Student .

# Inferred triple
ex:Arben rdf:type ex:Person .
```

### 2. Domain Inference

Nese property teaches ka si domain klasen Professor dhe
Ermira ligjeron SemanticTechnologies, atehere mund te
konkludojme se Ermira eshte nje instance e klases Professor.

Kjo ndodh sepse domain percakton klasen se ciles i perket
subjekti i nje property.

```turtle
ex:teaches rdfs:domain ex:Professor .
ex:Ermira ex:teaches ex:SemanticTechnologies .

# Inferred triple
ex:Ermira rdf:type ex:Professor .
```

### 3. Range Inference

Nese property enrolledIn ka si range klasen Course dhe
Arben eshte regjistruar ne SemanticTechnologies, atehere
mund te konkludojme se SemanticTechnologies eshte nje
instance e klases Course.

Kjo ndodh sepse range percakton klasen se ciles i perket
objekti i nje property.

```turtle
ex:enrolledIn rdfs:range ex:Course .
ex:Arben ex:enrolledIn ex:SemanticTechnologies .

# Inferred triple
ex:SemanticTechnologies rdf:type ex:Course .
```

### 4. RDFS Inference

#### Example 1

Meqenese Professor eshte nenklase e Person dhe Professor1
eshte nje instance e Professor, mund te konkludojme se
Professor1 eshte gjithashtu Person.

```turtle
ex:Professor rdfs:subClassOf ex:Person .
ex:Professor1 rdf:type ex:Professor .

# Inferred triple
ex:Professor1 rdf:type ex:Person .
```

#### Example 2

Meqenese property hasName ka si domain klasen Person dhe
Student1 ka emrin Ardi, mund te konkludojme se Student1
eshte nje instance e Person.

```turtle
ex:hasName rdfs:domain ex:Person .
ex:Student1 ex:hasName "Ardi" .

# Inferred triple
ex:Student1 rdf:type ex:Person .
```

Keto dy fakte mund te nxirren automatikisht permes
rregullave te RDFS, pa pasur nevoje qe te deklarohen
drejtperdrejt ne model.

### 5. RDF vs RDFS

RDF (Resource Description Framework) perdoret per te
perfaqesuar te dhenat dhe marredheniet ne formen e
triples: Subject, Predicate dhe Object.

RDFS (RDF Schema) zgjeron RDF duke mundesuar percaktimin
e klasave, nenklasave, properties, domain dhe range.

RDFS eshte me i rendesishem per perfaqesimin e njohurive
te strukturuara, sepse organizon te dhenat ne menyre
hierarkike, percakton kuptimin e tyre dhe mundeson
nxjerrjen automatike te njohurive te reja pa i deklaruar
ato drejtperdrejt.

Pra, RDF pershkruan faktet, ndersa RDFS percakton
strukturen dhe kuptimin e ketyre fakteve.