CELLS = [
("md", r"""
# Pandas in Detail

**SSL Handbook companion notebook 04** · Compiled by Sanidhya Saraf

Pandas was not part of the SSL course, but it is the standard tool for working with tables in Python. This notebook teaches it from scratch on one realistic dataset: **lab submissions** from a Software Systems Lab style course (30 students, 8 labs), with the usual mess you meet in real exports: day-first dates, missing submissions, a duplicated row and inconsistent text.

| Part | Topics |
|---|---|
| 1 | Mental model: Series, DataFrame, index, alignment |
| 2 | Creating DataFrames, reading CSV, dates |
| 3 | Inspecting data |
| 4 | Selecting: `[]`, `loc`, `iloc`, boolean masks, `query` |
| 5 | Missing data and duplicates |
| 6 | Copies, views and Copy-on-Write |
| 7 | New columns, vectorised maths, `np.where`, `pd.cut`, `map` |
| 8 | `.str` and `.dt` accessors |
| 9 | Sorting, ranking, counting |
| 10 | GroupBy: `agg`, named aggregation, `transform`, `filter`, iterating |
| 11 | Reshaping: `pivot_table`, `pivot`, `stack`, `melt`, `crosstab` |
| 12 | MultiIndex |
| 13 | Combining: `merge`, `concat` |
| 14 | Shifts and windows |
| 15 | Loops versus vectorisation |
| 16 | Capstone: a complete course report |
| 17 | Cheat sheet and exercises |

Run cells top to bottom with **Shift+Enter**, then change things and rerun.
"""),
("code", r"""
import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)
print("pandas", pd.__version__, "| numpy", np.__version__)
"""),
("md", r"""
## 1. Mental model

| Object | Think of it as |
|---|---|
| `Series` | a 1-D NumPy array **plus labels** (the *index*) and a name |
| `DataFrame` | a dict of Series (the columns) that all **share one index** (the row labels) |
| `Index` | the labels. Default: `0, 1, 2, ...` (a `RangeIndex`) |

The most important behaviour: **operations align on labels, not on positions.**
"""),
("code", r"""
s = pd.Series([10, 20, 30], index=["a", "b", "c"], name="marks")
print(s)
print("s['b'] =", s["b"], "| s.iloc[1] =", s.iloc[1])
print("values:", s.to_numpy(), "| index:", list(s.index))
"""),
("code", r"""
s1 = pd.Series([1, 2, 3], index=["a", "b", "c"])
s2 = pd.Series([10, 20, 30], index=["b", "c", "d"])
s1 + s2            # aligned by label: 'a' and 'd' have no partner, so NaN
"""),
("md", r"""
> **Pitfall.** Two Series with different indexes combine by label, which silently produces `NaN`s. For positional maths use `.to_numpy()` on one side, or `reset_index(drop=True)` on both.

## 2. Creating DataFrames and reading files

### 2.1 From Python objects
"""),
("code", r"""
d1 = pd.DataFrame({"name": ["Asha", "Ravi", "Meera"], "cpi": [9.1, 8.4, 9.7], "year": [2, 3, 2]})   # dict of columns
d2 = pd.DataFrame([{"name": "Asha", "cpi": 9.1}, {"name": "Ravi"}])                                  # list of row dicts
d3 = pd.DataFrame([("Lab 1", 28, 7.4), ("Lab 2", 29, 6.9)], columns=["lab", "n", "avg"])           # list of tuples + names
d4 = pd.DataFrame(np.arange(6).reshape(2, 3), columns=list("xyz"), index=["r1", "r2"])            # from NumPy
print(d2, "\n")
d1
"""),
("code", r"""
print(d1.shape, "| columns:", list(d1.columns), "| index:", d1.index)
print(d1.dtypes)
"""),
("md", r"""
### 2.2 Reading a CSV

`data/submissions.csv` has one row per (student, lab) submission; `data/students.csv` has one row per student. Both are made by `data/make_lab_data.py`.
"""),
("code", r"""
sub = pd.read_csv("data/submissions.csv")
students = pd.read_csv("data/students.csv")
sub.head()
"""),
("md", r"""
Useful `read_csv` arguments:

| Argument | Meaning |
|---|---|
| `sep=";"` | field separator (default `,`); `sep=r"\s+"` for whitespace |
| `header=None`, `names=[...]` | file has no header row / give column names |
| `usecols=["a", "b"]` | read only some columns |
| `dtype={"Roll": "string"}` | force types |
| `na_values=["-", "NA"]` | extra strings to treat as missing |
| `parse_dates=["SubmittedOn"]` | parse dates while reading |
| `index_col="Roll"` | use a column as the row index |
| `nrows=1000` | read only the first rows of a huge file |

### 2.3 Dates

`SubmittedOn` was read as **text** in day-first format (`07/08/2026` is 7 August). Say so, or `05/09/2026` becomes **May 9**.
"""),
("code", r"""
print(pd.to_datetime("05/09/2026"), "<- month-first guess")
print(pd.to_datetime("05/09/2026", dayfirst=True), "<- day-first")
sub["SubmittedOn"] = pd.to_datetime(sub["SubmittedOn"], dayfirst=True)   # or format="%d/%m/%Y" (strict, faster)
sub.dtypes
"""),
("md", r"""
## 3. Inspecting data
"""),
("code", r"""
sub.info()     # dtypes and NON-NULL counts: missing values show up here
"""),
("code", r"""
sub.describe().round(2)
"""),
("code", r"""
print(sub["Topic"].value_counts(), "\n")
print("students:", sub["Roll"].nunique(), "| labs:", sorted(sub["Lab"].unique()))
sub.sample(3, random_state=0)
"""),
("md", r"""
Already visible: the `Topic` column has `" bash "` and `"GIT"`, and `Marks` has fewer non-null values than rows. We fix both below.

## 4. Selecting data

| Syntax | Selects | Notes |
|---|---|---|
| `df["Marks"]` | one column → **Series** | |
| `df[["Roll", "Marks"]]` | several columns → **DataFrame** | double brackets |
| `df[mask]` | rows where the boolean Series `mask` is True | |
| `df.loc[rows, cols]` | by **label** | slices *include* the end label |
| `df.iloc[rows, cols]` | by **position** | slices *exclude* the end |
| `df.at[label, col]`, `df.iat[i, j]` | one scalar | fastest |
"""),
("code", r"""
print(type(sub["Marks"]).__name__, type(sub[["Roll", "Marks"]]).__name__)
sub.loc[0:2, ["Roll", "Lab", "Marks"]]        # labels 0, 1, 2 (inclusive!)
"""),
("code", r"""
sub.iloc[0:2, 1:4]                            # positions 0, 1 and columns 1, 2, 3
"""),
("md", r"""
### Boolean masks

Combine with `&`, `|`, `~` and **parentheses** (`&` binds tighter than `>`). Python's `and`/`or` raise "the truth value of a Series is ambiguous".
"""),
("code", r"""
mask = (sub["Lab"] == 3) & (sub["Marks"] >= 9)
sub[mask][["Roll", "Topic", "Marks"]]
"""),
("code", r"""
sub[sub["Lab"].isin([1, 8]) & sub["Marks"].between(9, 10)].head(3)
"""),
("code", r"""
limit = 2
sub.query("LateDays > @limit and Attempts >= 3")     # @ refers to a Python variable
"""),
("code", r"""
sub.loc[sub["Lab"] == 5, "Marks"].mean()             # mask for rows, name for the column
"""),
("md", r"""
## 5. Missing data and duplicates

`NaN` (and `NaT` for dates) mean "missing". `NaN != NaN`, so always test with `isna()`.
"""),
("code", r"""
print("np.nan == np.nan ->", np.nan == np.nan)
print(sub.isna().sum())
"""),
("code", r"""
missing = sub["Marks"].isna()
print("not submitted:", missing.sum())
sub[missing][["Roll", "Lab", "Topic", "SubmittedOn", "Marks"]].head()
"""),
("md", r"""
| Method | Effect |
|---|---|
| `df.dropna()` | drop rows with **any** NaN |
| `df.dropna(subset=["Marks"])` | only look at some columns |
| `df.fillna(0)` / `df.fillna({"Marks": 0})` | fill everywhere / per column |
| `s.ffill()`, `s.bfill()`, `s.interpolate()` | carry forward, carry backward, linear fill |
| `df.duplicated()` / `df.drop_duplicates()` | find / drop repeated rows |

Whether to drop or fill depends on meaning. Here a missing lab is a **zero** for grading, but should be **excluded** when measuring how hard a lab was.
"""),
("code", r"""
print("exact duplicate rows:", sub.duplicated().sum())
print("duplicate (Roll, Lab) keys:", sub.duplicated(subset=["Roll", "Lab"]).sum())
sub = sub.drop_duplicates(subset=["Roll", "Lab"]).reset_index(drop=True)
print("rows now:", len(sub))
"""),
("md", r"""
## 6. Copies, views and Copy-on-Write

The pandas version of Python's mutability lesson.

| Rule | Example |
|---|---|
| Assign with **one** `loc` on the frame you own | `df.loc[df["LateDays"] > 0, "Late"] = True` |
| Never chain two indexers in an assignment | **wrong:** `df[df["LateDays"] > 0]["Late"] = True` |
| Take `.copy()` when you keep a filtered subset to modify | `done = df[~missing].copy()` |

In **pandas 3** (used here) Copy-on-Write is always on: every indexing result behaves like a copy, so chained assignment **never** changes the original and pandas warns. In pandas 2 it sometimes worked and gave `SettingWithCopyWarning`. The rules work in both.
"""),
("code", r"""
done = sub[sub["Marks"].notna()].copy()       # submitted work only, as an independent frame
t = sub.head(3).copy()
t[t["Lab"] > 0]["Attempts"] = -1              # chained: modifies a temporary copy (pandas 3 warns)
print(t["Attempts"].tolist())
t.loc[t["Lab"] > 0, "Attempts"] = -1          # correct
print(t["Attempts"].tolist())
"""),
("md", r"""
## 7. New columns and vectorised maths

Column arithmetic is element-wise and aligned on the index, like NumPy. No loops.
"""),
("code", r"""
sub["Topic"] = sub["Topic"].str.strip().str.lower()            # clean text first (see section 8)
sub["Score"] = sub["Marks"].fillna(0)                          # for grading, missing counts as 0
sub["Penalty"] = np.minimum(sub["LateDays"] * 0.5, 2.0)        # half a mark per late day, at most 2
sub["Final"] = (sub["Score"] - sub["Penalty"]).clip(lower=0)
sub["OnTime"] = np.where(sub["LateDays"] == 0, "on time", "late")   # vectorised if/else
sub[["Roll", "Lab", "Marks", "LateDays", "Score", "Penalty", "Final", "OnTime"]].head()
"""),
("code", r"""
sub["Band"] = pd.cut(sub["Final"], bins=[-0.1, 4, 6, 8, 10], labels=["weak", "ok", "good", "excellent"])   # bin numbers
part = {"unix": "shell", "bash": "shell", "sed-awk": "shell", "git": "tools", "make-gdb": "tools",
        "html-css": "web", "javascript": "web", "python": "python"}
sub["Part"] = sub["Topic"].map(part)                           # recode with a dict
sub = sub.assign(Efficiency=lambda d: d["Final"] / d["Attempts"])   # assign returns a new frame
sub[["Topic", "Part", "Final", "Band", "Attempts", "Efficiency"]].head()
"""),
("md", r"""
| Tool | Runs on | Use for |
|---|---|---|
| column arithmetic, `np.where`, `np.minimum`, `clip` | whole columns | **almost everything** (fast) |
| `pd.cut(s, bins, labels)` / `pd.qcut(s, q)` | a column | fixed bins / equal-count bins |
| `s.map(dict_or_func)` | each element | lookups and recoding |
| `s.apply(func)` | each element | when nothing vectorised exists |
| `df.apply(func, axis=1)` | each **row** | last resort: a hidden Python loop |
| `rename`, `drop(columns=...)`, `astype` | the frame | tidying |

## 8. The `.str` and `.dt` accessors
"""),
("code", r"""
print(sub["Topic"].value_counts().head(3).to_dict())                    # " bash " and "GIT" are fixed
print(students["Name"].str.upper().head(3).tolist(), students["Name"].str.startswith("A").sum(),
      students["Roll"].str[:3].unique().tolist())
deadline = pd.Timestamp("2026-08-07") + pd.to_timedelta((sub["Lab"] - 1) * 7, unit="D")
sub["Deadline"] = deadline
sub["DaysLate"] = (sub["SubmittedOn"] - sub["Deadline"]).dt.days        # Timedelta -> int days (NaN if missing)
print("recorded LateDays agree with dates:", (sub["DaysLate"].dropna() == sub.loc[sub["DaysLate"].notna(), "LateDays"]).all())
sub[["Lab", "SubmittedOn", "Deadline", "DaysLate"]].head(3).assign(
    weekday=lambda d: d["SubmittedOn"].dt.day_name(), month=lambda d: d["SubmittedOn"].dt.month)
"""),
("md", r"""
## 9. Sorting, ranking, counting
"""),
("code", r"""
sub.sort_values(["Lab", "Final"], ascending=[True, False]).head(4)[["Lab", "Roll", "Final"]]
"""),
("code", r"""
print(sub.nlargest(3, "Attempts")[["Roll", "Lab", "Attempts"]], "\n")
sub["RankInLab"] = sub.groupby("Lab")["Final"].rank(ascending=False, method="min")   # 1 = best in that lab
print(sub["Band"].value_counts(sort=False))
"""),
("md", r"""
## 10. GroupBy: split, apply, combine

`df.groupby(keys)` **splits** the rows into groups, you **apply** a function to each, and pandas **combines** the results.

| Pattern | Result shape |
|---|---|
| `g["col"].mean()` (or `sum`, `max`, `size`, `count`, ...) | one row per group |
| `g.agg(new=("col", "func"), ...)` | one row per group, named columns (**named aggregation**) |
| `g["col"].transform("mean")` | **same length as the original**: the group's value on every row |
| `g.filter(lambda sub: cond)` | original rows of the groups that pass |
| `for key, sub in g:` | iterate: `key` is the group label (a tuple for several keys) |
"""),
("code", r"""
sub.groupby("Topic")["Final"].mean().sort_values().round(2)       # hardest labs first
"""),
("code", r"""
labs = sub.groupby(["Lab", "Topic"]).agg(
    submitted=("Marks", "count"),        # count ignores NaN
    students=("Roll", "size"),           # size counts rows
    avg_marks=("Marks", "mean"),
    late=("LateDays", lambda s: (s > 0).sum()),
    max_attempts=("Attempts", "max"),
)
labs.round(2)
"""),
("code", r"""
labs.reset_index().head(3)          # keys back to columns (or groupby(..., as_index=False))
"""),
("code", r"""
sub["VsLabAvg"] = sub["Final"] - sub.groupby("Lab")["Final"].transform("mean")    # transform keeps the shape
sub[["Roll", "Lab", "Final", "VsLabAvg"]].head(3).round(2)
"""),
("code", r"""
for part_name, g in sub.groupby("Part"):
    best = g.loc[g["Final"].idxmax()]
    print(f"{part_name:7s} {len(g):3d} rows, best {best['Roll']} lab {best['Lab']} ({best['Final']})")
"""),
("code", r"""
perfect = sub.groupby("Roll").filter(lambda g: g["Marks"].notna().all())    # students who submitted every lab
print(perfect["Roll"].nunique(), "of", sub["Roll"].nunique(), "students submitted all 8 labs")
"""),
("md", r"""
## 11. Reshaping

**Long** format: one row per observation (our file). **Wide** format: one row per entity, one column per value of a variable (for example one column per lab).

| Function | Direction | Notes |
|---|---|---|
| `pivot_table(index, columns, values, aggfunc="mean")` | long → wide | aggregates duplicates |
| `pivot(index, columns, values)` | long → wide | errors on duplicates |
| `melt(id_vars, value_vars)` | wide → long | |
| `stack()` / `unstack()` | columns ↔ inner index level | |
| `pd.crosstab(a, b)` | counts table | |
"""),
("code", r"""
grid = sub.pivot_table(index="Roll", columns="Lab", values="Final")     # one row per student, one column per lab
grid.columns = [f"L{c}" for c in grid.columns]
grid.head()
"""),
("code", r"""
long_again = grid.reset_index().melt(id_vars="Roll", var_name="Lab", value_name="Final")
print(long_again.head(3), "\n")
print(labs["avg_marks"].unstack().round(1).iloc[:3, :3], "\n")   # Topic level becomes columns
pd.crosstab(sub["Part"], sub["Band"])
"""),
("md", r"""
## 12. MultiIndex

`labs` is indexed by `(Lab, Topic)`.
"""),
("code", r"""
print(labs.index.names, labs.index.nlevels)
print(labs.index.get_level_values("Topic")[:4].tolist())
print(labs.loc[(3, "sed-awk")])                    # one row: index with a tuple
labs.xs("git", level="Topic")                       # cross-section on one level
"""),
("md", r"""
`set_index([...])` builds a MultiIndex, `reset_index()` undoes it (`drop=True` discards it), `sort_index()` sorts by it, and `groupby(level=...)` groups on a level.

## 13. Combining DataFrames
"""),
("code", r"""
full = sub.merge(students, on="Roll", how="left", validate="many_to_one")    # add Name, Dept, Hostel
full[["Roll", "Name", "Dept", "Lab", "Final"]].head(3)
"""),
("md", r"""
| `how=` | Keeps |
|---|---|
| `"inner"` (default) | keys present in both |
| `"left"` / `"right"` | all keys of one side |
| `"outer"` | all keys; `indicator=True` adds `_merge` saying where each row came from |

`validate="many_to_one"` checks that every submission matches at most one student: it catches duplicate keys early.
"""),
("code", r"""
extra = pd.DataFrame({"Roll": ["25B1000", "25B9999"], "TA": ["Kiran", "Lata"]})
check = students.merge(extra, on="Roll", how="outer", indicator=True)
print(check["_merge"].value_counts(), "\n")
print(len(pd.concat([sub[sub["Lab"] == 1], sub[sub["Lab"] == 2]], ignore_index=True)), "rows after stacking two labs")
"""),
("md", r"""
## 14. Shifts and windows

`shift(1)` gives each row the **previous** row's value, `shift(-1)` the **next**. Inside a `groupby` it never crosses group boundaries. After sorting each student's labs in order, this compares consecutive labs for everyone at once.
"""),
("code", r"""
s = sub.sort_values(["Roll", "Lab"]).reset_index(drop=True)
g = s.groupby("Roll")
s["Prev"] = g["Final"].shift(1)
s["Change"] = g["Final"].diff()                         # Final minus previous lab's Final
s["Avg3"] = g["Final"].transform(lambda x: x.rolling(3, min_periods=1).mean())   # moving average of 3 labs
s["RunningTotal"] = g["Final"].cumsum()
s[["Roll", "Lab", "Final", "Prev", "Change", "Avg3", "RunningTotal"]].head(5).round(2)
"""),
("code", r"""
x = pd.Series([1.0, 2.0, 4.0, 8.0])
pd.DataFrame({"x": x, "shift1": x.shift(1), "diff": x.diff(), "pct_change": x.pct_change(), "cummax": x.cummax()})
"""),
("md", r"""
## 15. Loops versus vectorisation

**Task:** flag students whose mark **dropped in two consecutive labs** (a possible sign they need help).

First the loop that most people write first:
"""),
("code", r"""
flags_loop = []
for roll, g_ in sub.sort_values("Lab").groupby("Roll"):
    g_ = g_.reset_index(drop=True)
    for i in range(2, len(g_)):
        a, b, c = g_.iloc[i - 2], g_.iloc[i - 1], g_.iloc[i]
        if b["Final"] < a["Final"] and c["Final"] < b["Final"]:
            flags_loop.append((roll, int(c["Lab"])))
print(len(flags_loop), flags_loop[:5])
"""),
("code", r"""
s = sub.sort_values(["Roll", "Lab"]).reset_index(drop=True)
d = s.groupby("Roll")["Final"].diff()
two_drops = (d < 0) & (d.groupby(s["Roll"]).shift(1) < 0)
flags_vec = list(zip(s.loc[two_drops, "Roll"], s.loc[two_drops, "Lab"].astype(int)))
print(len(flags_vec), "| same as loop:", sorted(flags_vec) == sorted(flags_loop))
"""),
("code", r"""
import time
big = pd.concat([sub] * 200, ignore_index=True)
t0 = time.perf_counter(); v1 = big["Score"] - big["Penalty"]; t1 = time.perf_counter()
v2 = [r.Score - r.Penalty for r in big.itertuples()]; t2 = time.perf_counter()
v3 = [row["Score"] - row["Penalty"] for _, row in big.iterrows()]; t3 = time.perf_counter()
print(f"{len(big)} rows | vectorised {1e3*(t1-t0):.2f} ms | itertuples {1e3*(t2-t1):.1f} ms | iterrows {1e3*(t3-t2):.1f} ms")
"""),
("md", r"""
| Way | Speed | When |
|---|---|---|
| column expressions, `groupby`, `shift` | fastest | default choice |
| `itertuples()` | ok | truly sequential logic |
| `iterrows()` / `.iloc[i]` in a loop | slow; each row becomes a Series (mixed types upcast) | small data only |

## 16. Capstone: a complete course report

Everything above in one pipeline: per-student totals with the **best 7 of 8 labs**, grades, department summary, and a CSV export.
"""),
("code", r"""
best7 = (sub.sort_values("Final", ascending=False)
            .groupby("Roll").head(7)                     # top 7 rows per student
            .groupby("Roll")["Final"].sum()
            .rename("Best7"))
report = (sub.groupby("Roll").agg(Total=("Final", "sum"), Missed=("Marks", lambda m: m.isna().sum()),
                                  LateLabs=("LateDays", lambda l: (l > 0).sum()))
             .join(best7)
             .merge(students, left_index=True, right_on="Roll")
             .set_index("Roll"))
report["Percent"] = 100 * report["Best7"] / 70
report["Grade"] = pd.cut(report["Percent"], bins=[0, 50, 60, 70, 80, 90, 100],
                         labels=["FR", "DD", "CC", "BB", "AB", "AA"], include_lowest=True)
report["Rank"] = report["Best7"].rank(ascending=False, method="min").astype(int)
report.sort_values("Rank").head(8)[["Name", "Dept", "Total", "Best7", "Percent", "Grade", "Rank", "Missed"]].round(1)
"""),
("code", r"""
dept = report.groupby("Dept").agg(n=("Name", "size"), avg_pct=("Percent", "mean"),
                                  top=("Percent", "max"), missed=("Missed", "sum")).sort_values("avg_pct", ascending=False)
print(dept.round(1), "\n")
print(report["Grade"].value_counts(sort=False))
"""),
("code", r"""
import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(10, 3.5))
sub.groupby("Lab")["Marks"].mean().plot(kind="bar", ax=ax[0], color="#2E86C1", title="Average marks per lab")
report["Percent"].plot(kind="hist", bins=10, ax=ax[1], color="#8E44AD", edgecolor="white", title="Course percentage")
plt.tight_layout(); plt.show()
"""),
("code", r"""
report.reset_index().to_csv("data/course_report.csv", index=False)    # index=False: no junk index column
pd.read_csv("data/course_report.csv").head(2)
"""),
("md", r"""
## 17. Cheat sheet

| I want to ... | Code |
|---|---|
| read a CSV with day-first dates | `pd.read_csv(f)`, then `pd.to_datetime(df[c], dayfirst=True)` |
| count missing per column | `df.isna().sum()` |
| drop repeated keys | `df.drop_duplicates(subset=["k1", "k2"])` |
| clean text | `df[c].str.strip().str.lower()` |
| keep a subset to modify safely | `q = df[mask].copy()` |
| set values on some rows | `df.loc[cond, "col"] = v` |
| if/else column | `np.where(cond, x, y)` |
| numbers into bands | `pd.cut(s, bins=[...], labels=[...])` |
| counts per category | `df["c"].value_counts()` |
| named stats per group | `df.groupby("k").agg(n=("v", "size"), avg=("v", "mean"))` |
| group value on every row | `df.groupby("k")["v"].transform("mean")` |
| top n rows per group | `df.sort_values("v", ascending=False).groupby("k").head(n)` |
| long → wide | `df.pivot_table(index=..., columns=..., values=...)` |
| previous row in a group | `df.groupby("k")["v"].shift(1)` |
| join on a key | `a.merge(b, on="k", how="left", validate="many_to_one")` |
| back to NumPy | `s.to_numpy()` |

## Exercises

1. For each lab, the student with the highest `Final` (use `idxmax` inside a `groupby`).
2. Each student's share of their department's total `Best7` (`transform` on the report).
3. A table with departments as rows, parts (`shell`, `tools`, `web`, `python`) as columns, and the average `Final` as values.
4. The students whose `Avg3` (moving average of 3 labs) ever fell below 5.
"""),
("code", r"""
# 1
sub.loc[sub.groupby("Lab")["Final"].idxmax(), ["Lab", "Topic", "Roll", "Final"]]
"""),
("code", r"""
# 2
report["DeptShare"] = report["Best7"] / report.groupby("Dept")["Best7"].transform("sum")
print(report.groupby("Dept")["DeptShare"].sum().round(6).to_dict())     # each department sums to 1
"""),
("code", r"""
# 3
full.pivot_table(index="Dept", columns="Part", values="Final", aggfunc="mean").round(2)
"""),
("code", r"""
# 4
s = sub.sort_values(["Roll", "Lab"])
avg3 = s.groupby("Roll")["Final"].transform(lambda x: x.rolling(3, min_periods=3).mean())
sorted(s.loc[avg3 < 5, "Roll"].unique())
"""),
]
