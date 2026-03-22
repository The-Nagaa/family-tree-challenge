# Family Tree — Coding Challenge
**Author:** Poluri Venkata Naga Anjaneyulu
**Language:** Python 3.9+

---

## Problem Summary

Build a program that models the Arthur family tree and supports two operations:
- `ADD_CHILD` — add a child to any mother in the tree
- `GET_RELATIONSHIP` — find relatives of a person by relationship type

---

## Project Structure

```
family_tree/
├── main.py              # entry point — reads input file and prints output
├── family_tree.py       # FamilyTree class — core logic and initial tree setup
├── models/
│   └── person.py        # Person class — data model with relationship methods
├── tests/
│   └── test_family_tree.py  # unit tests
├── input.txt            # sample input file
└── README.md
```

---

## How to Run

**Requirements:** Python 3.9+ (no external dependencies)

```bash
python main.py input.txt
```

The program reads commands from the file and prints results to the console.

---

## Input Format

```
ADD_CHILD <mother_name> <child_name> <gender>
GET_RELATIONSHIP <name> <relationship>
```

Lines starting with `#` and empty lines are ignored.

## Output

- `ADD_CHILD` → `CHILD_ADDED`, `CHILD_ADDITION_FAILED`, or `PERSON_NOT_FOUND`
- `GET_RELATIONSHIP` → space-separated names in insertion order, `NONE`, or `PERSON_NOT_FOUND`

---

## Sample Input/Output

```
Input:
ADD_CHILD Flora Minerva Female
GET_RELATIONSHIP Remus Maternal-Aunt
GET_RELATIONSHIP Minerva Siblings

Output:
CHILD_ADDED
Dominique Minerva
Victoire Dominique Louis
```

---

## Relationships Supported

| Relationship     | Definition                              |
|------------------|-----------------------------------------|
| Son              | Male children                           |
| Daughter         | Female children                         |
| Siblings         | Brothers and sisters (same mother)      |
| Paternal-Uncle   | Father's brothers                       |
| Maternal-Uncle   | Mother's brothers                       |
| Paternal-Aunt    | Father's sisters                        |
| Maternal-Aunt    | Mother's sisters                        |
| Sister-In-Law    | Spouse's sisters + wives of siblings    |
| Brother-In-Law   | Spouse's brothers + husbands of siblings|

---

## Running Tests

```bash
python -m pytest tests/ -v
```

---

## Design Decisions

- **OOP design**: `Person` class owns all relationship logic. `FamilyTree` handles tree operations and initial setup. `main.py` handles I/O only.
- **Children are always added through mothers** — as required by the spec.
- **Insertion order is preserved** — Python lists maintain insertion order, so output matches the order members were added.
- **Extensible** — adding a new relationship only requires adding a method to `Person` and registering it in `FamilyTree.get_relationship()`.
- **No external database** — all data is stored in memory using plain Python objects.

---

## Assumptions

- Gender is either `Male` or `Female`
- A person can only have one spouse
- `ADD_CHILD` always goes through the mother
- If a person has no relations matching the query, `NONE` is returned
- Names are case-sensitive
