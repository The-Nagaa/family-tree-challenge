# tests/test_family_tree.py
# Unit tests for the family tree solution.
# Run with: python -m pytest tests/ -v

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from family_tree import FamilyTree


class TestAddChild:
    def setup_method(self):
        # fresh tree for each test
        self.tree = FamilyTree()

    def test_add_child_success(self):
        result = self.tree.add_child('Flora', 'Minerva', 'Female')
        assert result == 'CHILD_ADDED'

    def test_add_child_mother_not_found(self):
        result = self.tree.add_child('Luna', 'Lola', 'Female')
        assert result == 'PERSON_NOT_FOUND'

    def test_add_child_to_male_fails(self):
        # Ted is male, cannot be a mother
        result = self.tree.add_child('Ted', 'Bella', 'Female')
        assert result == 'CHILD_ADDITION_FAILED'

    def test_added_child_appears_in_siblings(self):
        self.tree.add_child('Flora', 'Minerva', 'Female')
        result = self.tree.get_relationship('Minerva', 'Siblings')
        assert 'Victoire' in result
        assert 'Dominique' in result
        assert 'Louis' in result

    def test_added_child_has_correct_parents(self):
        self.tree.add_child('Flora', 'Minerva', 'Female')
        minerva = self.tree.members['Minerva']
        assert minerva.mother.name == 'Flora'
        assert minerva.father.name == 'Bill'


class TestGetRelationship:
    def setup_method(self):
        self.tree = FamilyTree()

    def test_person_not_found(self):
        result = self.tree.get_relationship('Unknown', 'Siblings')
        assert result == 'PERSON_NOT_FOUND'

    def test_no_results_returns_none(self):
        # Charlie has no children
        result = self.tree.get_relationship('Charlie', 'Son')
        assert result == 'NONE'

    def test_siblings(self):
        self.tree.add_child('Flora', 'Minerva', 'Female')
        result = self.tree.get_relationship('Minerva', 'Siblings')
        assert result == 'Victoire Dominique Louis'

    def test_maternal_aunt(self):
        self.tree.add_child('Flora', 'Minerva', 'Female')
        result = self.tree.get_relationship('Remus', 'Maternal-Aunt')
        assert result == 'Dominique Minerva'

    def test_sister_in_law(self):
        result = self.tree.get_relationship('Lily', 'Sister-In-Law')
        assert result == 'Darcy Alice'

    def test_son(self):
        result = self.tree.get_relationship('Victoire', 'Son')
        assert result == 'Remus'

    def test_daughter(self):
        result = self.tree.get_relationship('Ronald', 'Daughter')
        assert result == 'Rose'

    def test_paternal_uncle(self):
        # Hugo's father is Ronald
        # Ronald's brothers are Bill, Charlie, Percy
        result = self.tree.get_relationship('Hugo', 'Paternal-Uncle')
        assert 'Bill' in result
        assert 'Charlie' in result
        assert 'Percy' in result

    def test_maternal_uncle(self):
        # Draco's mother is Rose
        # Rose's brothers: Hugo
        result = self.tree.get_relationship('Draco', 'Maternal-Uncle')
        assert result == 'Hugo'

    def test_paternal_aunt(self):
        # Hugo's father is Ronald
        # Ronald's sisters: Ginerva
        result = self.tree.get_relationship('Hugo', 'Paternal-Aunt')
        assert result == 'Ginerva'

    def test_maternal_aunt(self):
        # Draco's mother is Rose
        # Rose has no sisters
        result = self.tree.get_relationship('Draco', 'Maternal-Aunt')
        assert result == 'NONE'

    def test_brother_in_law(self):
        # James is married to Darcy
        # James's siblings: Albus (M), Lily (F)
        # Darcy's brothers: none
        # Lily's husband: none
        # Albus is James's brother-in-law via being Darcy's... wait
        # Brother-in-law of Darcy = spouse's brothers + husbands of siblings
        # Darcy's spouse = James, James's brothers = Albus
        result = self.tree.get_relationship('Darcy', 'Brother-In-Law')
        assert 'Albus' in result

    def test_unknown_relationship(self):
        result = self.tree.get_relationship('Lily', 'Cousin')
        assert result == 'NONE'


class TestEdgeCases:
    def setup_method(self):
        self.tree = FamilyTree()

    def test_root_has_no_maternal_aunt(self):
        # Arthur is root, has no mother
        result = self.tree.get_relationship('Arthur', 'Maternal-Aunt')
        assert result == 'NONE'

    def test_unmarried_person_sister_in_law_via_brothers(self):
        # Charlie has no spouse but his brothers Bill, Percy, Ronald have wives
        # so Charlie's Sister-In-Law = Flora, Audrey, Helen
        result = self.tree.get_relationship('Charlie', 'Sister-In-Law')
        assert 'Flora' in result
        assert 'Audrey' in result
        assert 'Helen' in result

    def test_add_multiple_children_to_same_mother(self):
        self.tree.add_child('Flora', 'Minerva', 'Female')
        self.tree.add_child('Flora', 'Crispin', 'Male')
        result = self.tree.get_relationship('Crispin', 'Siblings')
        assert 'Victoire' in result
        assert 'Minerva' in result
