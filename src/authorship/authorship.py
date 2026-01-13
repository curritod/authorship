#!/usr/bin/env python3

import sys
import json
from collections import OrderedDict

def load_data(filename):
    """Load JSON file
    """
    with open(filename, "r") as f:
        return json.load(f)

def generate_aa_header(data):
    """Generate A&A author and institution section from JSON data.
    """

    # Sort authors alphabetically by last name
    authors = sorted(data["authors"], key=lambda a: a["last name"])

    # Determine institution numbering (order of first appearance)
    inst_map = OrderedDict()
    inst_counter = 1

    for author in authors:
        for inst_id in author["affiliation"]:
            if inst_id not in inst_map:
                inst_map[inst_id] = inst_counter
                inst_counter += 1

    # Generate author block
    author_lines = []
    for author in authors:
        inst_numbers = [
            str(inst_map[i]) for i in author["affiliation"]
        ]
        inst_str = ",".join(inst_numbers)
        author_lines.append(
            f"{author['display name']}\\inst{{{inst_str}}}"
        )

    author_block = " \\and\n".join(author_lines)

    # Generate institute block
    institute_lines = []
    for inst_id, number in inst_map.items():
        institute_lines.append(data["institutions"][inst_id])

    institute_block = " \\and\n".join(institute_lines)

    return (
        "\\author{\n"
        + author_block
        + "\n}\n\n"
        "\\institute{\n"
        + institute_block
        + "\n}"
    )


if __name__ == "__main__":
    
    if len(sys.argv) != 3:
        print("Usage: script.py INPUTFILE OUTPUTFILE")
        sys.exit(1)

    #Generate data from input file
    input_file = sys.argv[1]
    data = load_data(input_file)
    aa_header = generate_aa_header(data)

    #Export to file
    output_file = sys.argv[2] 
    with open(output_file, "w") as f:
        f.write(aa_header)