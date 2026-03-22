# family_tree.py
# The FamilyTree class holds all members and handles the two main operations:
#   - add_child: add a new child to a mother in the tree
#   - get_relationship: find people by their relationship to a given person
#
# The initial Arthur family tree is built in _build_initial_tree().
# All children are added through their mother, as required by the spec.

from models.person import Person


class FamilyTree:
    def __init__(self):
        self.members = {}
        self._build_initial_tree()

    # ---------- internal helpers ----------

    def _create_person(self, name, gender):
        person = Person(name, gender)
        self.members[name] = person
        return person

    def _marry(self, name1, name2):
        # set up a two-way spouse link between two people
        p1 = self.members[name1]
        p2 = self.members[name2]
        p1.spouse = p2
        p2.spouse = p1

    def _add_child(self, mother_name, child_name, gender):
        # internal method — assumes mother exists and is female
        mother = self.members[mother_name]
        child = Person(child_name, gender)
        self.members[child_name] = child
        child.mother = mother
        child.father = mother.spouse
        mother.children.append(child)
        if mother.spouse:
            mother.spouse.children.append(child)
        return child

    # ---------- public API ----------

    def add_child(self, mother_name, child_name, gender):
        """
        Adds a child to the family tree through their mother.
        Returns:
            'PERSON_NOT_FOUND'     - if the mother doesn't exist
            'CHILD_ADDITION_FAILED' - if the named person is male (can't be a mother)
            'CHILD_ADDED'          - on success
        """
        if mother_name not in self.members:
            return 'PERSON_NOT_FOUND'

        mother = self.members[mother_name]

        if mother.is_male():
            return 'CHILD_ADDITION_FAILED'

        self._add_child(mother_name, child_name, gender)
        return 'CHILD_ADDED'

    def get_relationship(self, name, relationship):
        """
        Returns the names of people who have the given relationship to 'name'.
        Names are returned in the order they were added to the tree.
        Returns 'PERSON_NOT_FOUND' if the person doesn't exist.
        Returns 'NONE' if no one matches the relationship.
        """
        if name not in self.members:
            return 'PERSON_NOT_FOUND'

        person = self.members[name]

        relationship_map = {
            'Son':            person.get_sons,
            'Daughter':       person.get_daughters,
            'Siblings':       person.get_siblings,
            'Paternal-Uncle': person.get_paternal_uncle,
            'Maternal-Uncle': person.get_maternal_uncle,
            'Paternal-Aunt':  person.get_paternal_aunt,
            'Maternal-Aunt':  person.get_maternal_aunt,
            'Sister-In-Law':  person.get_sister_in_law,
            'Brother-In-Law': person.get_brother_in_law,
        }

        if relationship not in relationship_map:
            return 'NONE'

        result = relationship_map[relationship]()

        if not result:
            return 'NONE'

        return ' '.join(p.name for p in result)

    # ---------- initial family tree ----------

    def _build_initial_tree(self):
        """
        Builds the Arthur family tree as described in the problem.
        All children are added through their mothers.
        Spouses who married into the family are created separately and linked.
        """

        # root couple
        self._create_person('Arthur', 'Male')
        self._create_person('Margret', 'Female')
        self._marry('Arthur', 'Margret')

        # Arthur and Margret's children
        self._add_child('Margret', 'Bill', 'Male')
        self._add_child('Margret', 'Charlie', 'Male')
        self._add_child('Margret', 'Percy', 'Male')
        self._add_child('Margret', 'Ronald', 'Male')
        self._add_child('Margret', 'Ginerva', 'Female')

        # Bill married Flora, their children
        self._create_person('Flora', 'Female')
        self._marry('Bill', 'Flora')
        self._add_child('Flora', 'Victoire', 'Female')
        self._add_child('Flora', 'Dominique', 'Female')
        self._add_child('Flora', 'Louis', 'Male')

        # Victoire married Ted, their child
        self._create_person('Ted', 'Male')
        self._marry('Victoire', 'Ted')
        self._add_child('Victoire', 'Remus', 'Male')

        # Percy married Audrey, their children
        self._create_person('Audrey', 'Female')
        self._marry('Percy', 'Audrey')
        self._add_child('Audrey', 'Molly', 'Female')
        self._add_child('Audrey', 'Lucy', 'Female')

        # Ronald married Helen, their children
        self._create_person('Helen', 'Female')
        self._marry('Ronald', 'Helen')
        self._add_child('Helen', 'Rose', 'Female')
        self._add_child('Helen', 'Hugo', 'Male')

        # Rose married Malfoy, their children
        self._create_person('Malfoy', 'Male')
        self._marry('Rose', 'Malfoy')
        self._add_child('Rose', 'Draco', 'Male')
        self._add_child('Rose', 'Aster', 'Female')

        # Ginerva married Harry, their children
        self._create_person('Harry', 'Male')
        self._marry('Ginerva', 'Harry')
        self._add_child('Ginerva', 'James', 'Male')
        self._add_child('Ginerva', 'Albus', 'Male')
        self._add_child('Ginerva', 'Lily', 'Female')

        # James married Darcy
        self._create_person('Darcy', 'Female')
        self._marry('James', 'Darcy')

        # Albus married Alice, their children
        self._create_person('Alice', 'Female')
        self._marry('Albus', 'Alice')
        self._add_child('Alice', 'William', 'Male')
        self._add_child('Alice', 'Ron', 'Male')
        self._add_child('Alice', 'Ginny', 'Female')
