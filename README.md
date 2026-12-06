# Software Systems Lab Handbook (CS108 / CS104, IIT Bombay)

Compiled by Sanidhya Saraf. Structured, complete and verified notes for Software Systems Lab, plus a full **Pandas** guide that was not part of the course. Every chapter ends with a summary.

| You want to | Open |
|---|---|
| Revise the whole course | [`pdf/SSL-Handbook.pdf`](pdf/SSL-Handbook.pdf) (133 pages) |
| Read only one topic | [`pdf/chapters/`](pdf/chapters) (one PDF per chapter) |
| Learn Pandas | [`pdf/chapters/13-pandas.pdf`](pdf/chapters/13-pandas.pdf) and [`notebooks/04_pandas.ipynb`](notebooks/04_pandas.ipynb) |
| Practise NumPy (views, axes, broadcasting) | [`notebooks/02_numpy.ipynb`](notebooks/02_numpy.ipynb) |
| Run the Python examples | [`notebooks/`](notebooks) |

## What is inside

| Part | Chapter | PDF | Notebook |
|---|---|---|---|
| I. The command line | 1. The Unix command line | ✓ | |
| | 2. Text tools, regex, `grep`, `find` | ✓ | |
| | 3. Shell mechanics: expansion, quoting, redirection | ✓ | |
| II. Scripting | 4. Bash scripting | ✓ | |
| | 5. sed and awk | ✓ | |
| III. Code management | 6. Git and GitHub | ✓ | |
| | 7. Compilation, Make, GDB, gprof | ✓ | |
| IV. The web | 8. HTML and CSS | ✓ | |
| | 9. JavaScript and the DOM | ✓ | |
| V. Python and data | 10. Python essentials | ✓ | `01_python_essentials.ipynb` |
| | 11. NumPy | ✓ | `02_numpy.ipynb` |
| | 12. Matplotlib | ✓ | `03_matplotlib.ipynb` |
| | 13. **Pandas** (not in the course) | ✓ | `04_pandas.ipynb` |
| VI. Documents | 14. LaTeX | ✓ | |
| Appendices | A. Same idea, different tool (Bash / awk / Python / JS compared) | ✓ | |
| | B. Syllabus, evaluation, study plan, lab exam checklist | ✓ | |

### Design and boxes in the PDF

Classic serif book layout (Latin Modern), steel-blue headings with purple accents and book-style running heads.

| Box | Meaning |
|---|---|
| Grey box titled **Key idea** in blue | The idea the section depends on |
| Purple left bar, **★** label | Worth remembering for quizzes and lab exams |
| Box titled **Pitfall** in red | A common mistake |
| Blue left bar, **Note** label | A precise detail or a common misconception, stated exactly |

Every command and output in the handbook was run on Ubuntu (Bash 5, GNU coreutils, GNU sed 4.9, gawk 5, GNU Make 4, Python 3.13, NumPy 2, Pandas 3, Node 22).

## Why both PDFs and notebooks?

- **PDF**: complete and in order. Best for revision before quizzes and lab exams, and for quick lookup.
- **Notebooks**: for learning by running and changing code. Only the Python side has them; Bash, Git, Make and the web are best practised in a real terminal or browser console.

## The Pandas material

The Pandas chapter and notebook teach Pandas from scratch on one realistic dataset: lab submissions from an SSL-style course (30 students, 8 labs) with day-first dates, missing submissions, a duplicated row and messy text. They cover reading and cleaning, `loc`/`iloc`/masks, missing data, Copy-on-Write, new columns (`np.where`, `pd.cut`, `map`), `.str`/`.dt`, `groupby` with named aggregation and `transform`, `pivot_table`, MultiIndex, `merge`, shifts and rolling windows, loops versus vectorisation, and a capstone course report (best 7 of 8 labs, grades, ranks, department summary).

The data is synthetic; regenerate it with `python notebooks/data/make_lab_data.py`.

## Repository layout

```
.
├── pdf/
│   ├── SSL-Handbook.pdf          full handbook
│   └── chapters/                 one PDF per chapter
├── latex/
│   ├── main.tex, preamble.tex    book source
│   └── chapters/                 one .tex file per chapter
├── notebooks/
│   ├── 01_python_essentials.ipynb
│   ├── 02_numpy.ipynb
│   ├── 03_matplotlib.ipynb
│   ├── 04_pandas.ipynb
│   └── data/                     submissions.csv, students.csv and their generator
├── examples/makefile-demo/       a runnable Makefile using every Chapter 7 idea
├── scripts/                      notebook sources, notebook builder, PDF splitter
├── Makefile                      make pdf / notebooks / chapters / all
└── requirements.txt
```

## Building

```bash
pip install -r requirements.txt
make pdf          # LaTeX -> pdf/SSL-Handbook.pdf  (needs a TeX Live install with latexmk)
make chapters     # split it into pdf/chapters/
make notebooks    # rebuild and execute every notebook from scripts/nb_*.py
make all
```

To just read the notebooks, open them on GitHub (outputs are saved) or run `jupyter lab` in `notebooks/`.

## Source

Built from two handwritten notebooks (85 scanned pages) taken during Software Systems Lab at IIT Bombay. The course slides and lab material belong to the course instructors; these notes are my own summary.
