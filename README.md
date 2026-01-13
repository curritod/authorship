# AuthorShip

<p align="center">
<img src="assets/authorship_image.png" alt="Skyshell Logo" width="85%">
</p>


**AuthorShip** is a Python utility for managing collaboration author lists and generating LaTeX-ready author headers for scientific papers. It supports structured JSON input and produces outputs compatible with the Astronomy & Astrophysics (A&A) journal style.

This package is designed for large collaborations where authors may share institutions and require reproducible, sorted author lists.

---

## Features

* Maintain a **single JSON file** with authors, institutions and email addresses.
* Automatically **sort authors alphabetically** by last name.
* Generate LaTeX ready `\author` and `\institute` blocks ready to paste into your A&A manuscript.

---

## Installation

The package consists of a single, ready to execute script. This script is called `authorship.py` and can be found inside the `src/authorship` folder. The easiest way to install the package is to clone the repository and add the package to your PATH variable:

```bash
git clone https://github.com/your-org/authorlist.git
cd authorship
export PATH="$(pwd)/authorship/src/authorship:$PATH"
```

This will make the script avaliable on your terminal session. IF you wish to have it avaliable on all future sessions, you need to do this change on your `.bashrc` file. You can achieve this with

```bash
echo 'export PATH="$(pwd)/src/authorship:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

To generate a LaTeX ready file then, you call the script as:

```bash
authorship.py input_list.json output.tex
```


## JSON Input Format

The JSON file fed into the package must follow a specific format containing the authors' data. Example:

```json
{
  "institutions": {
    "I01": "Institute of Physics",
    "I02": "Department of Astronomy",
    "I03": "National Research Laboratory"
  },

  "authors": [
    {
      "first name": "Alice Marie",
      "last name": "Smith",
      "display name": "A.~Smith",
      "affiliation": ["I01"],
      "email": "alice.ms@mail.com"
    },
    {
      "first name": "Jones",
      "last name": "Robert",
      "display name": "J.~Robert",
      "affiliation": ["I01", "I02"],
      "email": "bobjones@mail.com"
    },
    {
      "first name": "Caroline",
      "last name": "White",
      "display name": "C.~White",
      "affiliation": ["I03"],
      "email": "caroline.white@mail.com"
    }
  ]
}
```

From the above JSON file, the script will generate the following output

```LaTeX
\author{
J.~Robert\inst{1,2} \and
A.~Smith\inst{1} \and
C.~White\inst{3}
}

\institute{
Institute of Physics \and
Department of Astronomy \and
National Research Laboratory
}
```

that can be direcly pasted into your A&A manuscript.

**Notes:**

* `last_name` is used for **alphabetical sorting**.
* `display name` is how the author should appear in LaTeX.
* `affiliations` is a list of **institution Acronyms** referencing the `institutions` dictionary.


---

## Usage

Run the generator from the command line:

```bash
python script.py authors.json
```

Where `authors.json` is your input file.

The output is a LaTeX block like:

```latex
\author{
Bob Jones\inst{1,2} \and
Alice Smith\inst{1} \and
Carol White\inst{3}
}

\institute{
Institute of Physics \and
Department of Astronomy \and
National Research Laboratory
}
```

This can be directly pasted into your A&A manuscript.
