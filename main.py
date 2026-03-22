# main.py
# Entry point for the family tree program.
# Reads commands from a text file and prints results to console.
#
# Usage:
#   python main.py input.txt
#
# Supported commands:
#   ADD_CHILD <mother_name> <child_name> <gender>
#   GET_RELATIONSHIP <name> <relationship>

import sys
from family_tree import FamilyTree


def parse_and_run(file_path):
    tree = FamilyTree()

    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: could not find input file '{file_path}'")
        sys.exit(1)

    for line in lines:
        line = line.strip()

        # skip empty lines and comments
        if not line or line.startswith('#'):
            continue

        parts = line.split()

        if not parts:
            continue

        command = parts[0]

        if command == 'ADD_CHILD':
            if len(parts) != 4:
                print(f"Invalid ADD_CHILD command: {line}")
                continue
            _, mother_name, child_name, gender = parts
            print(tree.add_child(mother_name, child_name, gender))

        elif command == 'GET_RELATIONSHIP':
            if len(parts) != 3:
                print(f"Invalid GET_RELATIONSHIP command: {line}")
                continue
            _, name, relationship = parts
            print(tree.get_relationship(name, relationship))

        else:
            print(f"Unknown command: {command}")


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python main.py <input_file>")
        sys.exit(1)

    parse_and_run(sys.argv[1])
