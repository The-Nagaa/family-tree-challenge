# models/person.py
# Represents a single person in the family tree.
# Each person knows their parents, spouse, and children.


class Person:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender  # 'Male' or 'Female'
        self.mother = None
        self.father = None
        self.spouse = None
        self.children = []  # ordered by insertion (as required by the spec)

    def is_male(self):
        return self.gender == 'Male'

    def is_female(self):
        return self.gender == 'Female'

    # ---------- direct family helpers ----------

    def get_sons(self):
        return [c for c in self.children if c.is_male()]

    def get_daughters(self):
        return [c for c in self.children if c.is_female()]

    def get_siblings(self):
        # siblings share the same mother
        if self.mother is None:
            return []
        return [c for c in self.mother.children if c.name != self.name]

    def get_brothers(self):
        return [s for s in self.get_siblings() if s.is_male()]

    def get_sisters(self):
        return [s for s in self.get_siblings() if s.is_female()]

    # ---------- aunt / uncle helpers ----------

    def get_paternal_uncle(self):
        # father's brothers
        if self.father is None:
            return []
        return self.father.get_brothers()

    def get_maternal_uncle(self):
        # mother's brothers
        if self.mother is None:
            return []
        return self.mother.get_brothers()

    def get_paternal_aunt(self):
        # father's sisters
        if self.father is None:
            return []
        return self.father.get_sisters()

    def get_maternal_aunt(self):
        # mother's sisters
        if self.mother is None:
            return []
        return self.mother.get_sisters()

    # ---------- in-law helpers ----------

    def get_sister_in_law(self):
        result = []
        # spouse's sisters
        if self.spouse:
            result.extend(self.spouse.get_sisters())
        # wives of siblings
        for sibling in self.get_siblings():
            if sibling.is_male() and sibling.spouse:
                result.append(sibling.spouse)
        return result

    def get_brother_in_law(self):
        result = []
        # spouse's brothers
        if self.spouse:
            result.extend(self.spouse.get_brothers())
        # husbands of siblings
        for sibling in self.get_siblings():
            if sibling.is_female() and sibling.spouse:
                result.append(sibling.spouse)
        return result

    def __repr__(self):
        return f"Person({self.name}, {self.gender})"
