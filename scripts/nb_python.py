CELLS = [
("md", r"""
# Python Essentials

**SSL Handbook companion notebook 01** · Compiled by Sanidhya Saraf

The Python part of my SSL notes, runnable, plus the mutability section I needed later. Read Chapter 10 of the PDF for the compact version.

| Part | Topics |
|---|---|
| 1 | print, f-strings, casting, operators |
| 2 | Strings |
| 3 | Lists, tuples, sets, dicts |
| 4 | Comprehensions and built-ins |
| 5 | Functions, `*args`, `**kwargs`, lambda, scope |
| 6 | Mutability and aliasing |
| 7 | Files, exceptions, `re`, `sys`, `subprocess` |
| 8 | Classes |
| 9 | Exercises |
"""),
("md", r"""
## 1. Printing and operators
"""),
("code", r"""
x, big = 3.14159, 1234567
print("a", "b", sep="-", end="!\n")
print(f"{x:.1f} | {big:,} | {x=} | {7:04d} | {'cat':>6}|")
print(int("42") + 1, float("2.5") * 2, str(10) + "0")
print(7 / 2, 7 // 2, -7 // 2, 7 % 3, 2 ** 10)
print(5 << 2, 20 >> 2, 6 & 3, 6 | 3, 6 ^ 3, ~5)
print(True and False, True or False, not True)
a = [1]; b = [1]
print(a == b, a is b, None is None)
"""),
("md", r"""
## 2. Strings (immutable)
"""),
("code", r"""
s = "  Hello, World\n"
print(repr(s.strip()), s.strip().upper(), s.strip().replace("l", "j"), s.find("World"), s.find("zzz"))
w = "abcdefg"
print(w[2:5], w[2:5:2], w[::-1], w[-1], repr(w[10:20]))
print("a,b,,c".split(","), "a  b\tc".split(), "-".join(["x", "y", "z"]))
try:
    w[0] = "A"
except TypeError as e:
    print("TypeError:", e)
"""),
("md", r"""
## 3. Collections

| | ordered | mutable | duplicates |
|---|---|---|---|
| list `[]` | yes | yes | yes |
| tuple `()` | yes | **no** | yes |
| set `{}` | **no** | yes | **no** |
| dict `{k: v}` | yes (insertion) | yes | keys unique |
"""),
("code", r"""
fruits = ["apple", "banana", "cherry", "date"]
fruits[1:3] = ["mango", "watermelon"]; print(fruits)        # replace 2 with 2
fruits[1:2] = ["m", "w"]; print(fruits)                     # replace 1 with 2: grows
fruits[1:3] = ["w"]; print(fruits)                          # replace 2 with 1: shrinks
fruits.insert(2, "apple"); fruits.append("orange"); fruits.remove("apple")
print(fruits, fruits.pop(), fruits.pop(1), fruits)
nums = [3, 1, 2]; print(nums.sort(), nums, sorted([3, 1, 2], reverse=True))   # sort returns None!
"""),
("code", r"""
t = ("apple", "banana"); one = ("orange",); not_tuple = ("orange")
print(type(one).__name__, type(not_tuple).__name__)
y = list(t); y[1] = "kiwi"; t = tuple(y); print(t, t + ("fig",))
first, *mid, last = range(6); print(first, mid, last)
"""),
("code", r"""
A, B = {1, 2, 3}, {3, 4}
print(A | B, A & B, A - B, A ^ B, A.issubset({1, 2, 3, 4}), A.isdisjoint({9}))
A.discard(99)                    # no error
try:
    A.remove(99)
except KeyError:
    print("remove raises KeyError")
try:
    {[1, 2]}
except TypeError as e:
    print(e, "-> use a tuple instead:", {(1, 2)})
"""),
("code", r"""
d = {"name": "Sanidhya", "age": 20}
print(d.get("class"), d.get("class", "n/a"), "name" in d)
d["class"] = "upper"; d["age"] = 21
print(d.setdefault("age", 30), d.setdefault("city", "Pune"), d)
print(d.pop("city"), d.popitem(), d)
print({"x": 1} | {"x": 2, "y": 3}, dict(zip(["k1", "k2"], [1, 2])), dict(name="Bob", score=99))
for k, v in d.items():
    print(k, "->", v)
"""),
("md", r"""
## 4. Comprehensions and built-ins
"""),
("code", r"""
print([x**2 for x in range(5)])
print([x for x in range(10) if x % 2 == 0])                  # filter goes at the end
print(["Even" if x % 2 == 0 else "Odd" for x in range(4)])   # if-else goes at the front
print({x % 3 for x in range(10)}, {k: len(k) for k in ["ab", "cde"]})
matrix = [[1, 2], [3, 4], [5, 6]]
print([item for row in matrix for item in row])
print(round(3.14159, 2), abs(-4), pow(2, 5), sum([1, 2, 3]), max({"b": 1, "a": 9}), sorted({"b": 1, "a": 9}))
print(list(enumerate("ab")), list(zip([1, 2], "xy")), sorted(["pear", "fig", "apple"], key=len))
"""),
("md", r"""
## 5. Functions
"""),
("code", r"""
def my_function(a, b=10, *args, **kwargs):
    return a, b, args, kwargs

print(my_function(1, 2, 3, name="Dravid", age=25))
nums = [1, 2, 3]
print(my_function(nums))      # one argument: the list
print(my_function(*nums))     # unpacked
mul = lambda a, b: a * b; print(mul(5, 6))
"""),
("code", r"""
def bad(x, acc=[]):           # the default list is created ONCE
    acc.append(x); return acc
print(bad(1), bad(2))

def good(x, acc=None):
    acc = [] if acc is None else acc
    acc.append(x); return acc
print(good(1), good(2))
"""),
("code", r"""
count = 0
def increment():
    global count
    count += 1
increment(); increment(); print(count)

def outer():
    n = 0
    def inner():
        nonlocal n
        n += 1
    inner(); inner(); return n
print(outer())

num = 4
def broken():
    print(num)       # num is assigned below, so it is local everywhere in this function
    num = 3
try:
    broken()
except UnboundLocalError as e:
    print("UnboundLocalError:", e)
"""),
("md", r"""
## 6. Mutability and aliasing

`=` moves a label; it never copies. **Rebinding** a name never affects other names. **Mutating** a shared object is seen by every name pointing at it.
"""),
("code", r"""
a = [1, 2]; b = a; a += [3];     print("a += [3]    ->", b)   # mutation: b sees it
a = [1, 2]; b = a; a = a + [3];  print("a = a + [3] ->", b)   # rebinding: b does not
s = "hi"; s2 = s; s += "!";      print("str +=      ->", s2)  # str is immutable: always a new object
c = [1, 2, 3]; d = c[:]; d[0] = 9; print("slice copy  ->", c)
"""),
("code", r"""
def f(L): L.append(4)
def g(L): L = [0]
def h(L): L[:] = [0]
A = [1]; f(A); print(A); g(A); print(A); h(A); print(A)
G = [[0] * 3] * 3; G[0][0] = 1; print("[[0]*3]*3 ->", G)
G = [[0] * 3 for _ in range(3)]; G[0][0] = 1; print("comprehension ->", G)
t = (1, [2])
try:
    t[1] += [3]
except TypeError:
    pass
print("tuple after the failed += :", t)
"""),
("md", r"""
## 7. Files, exceptions, `re`, `sys`, `subprocess`
"""),
("code", r"""
with open("demo.txt", "w") as fh:
    fh.write("first line\n")
    fh.writelines(["second\n", "third\n"])
with open("demo.txt") as fh:
    for line in fh:
        print(line.strip())
print(open("demo.txt").readlines(), repr(open("demo.txt").read()[:10]))
import os; os.remove("demo.txt")
"""),
("code", r"""
def safe_div(text):
    try:
        result = 10 / int(text)
    except ValueError:
        return "not a number"
    except ZeroDivisionError:
        return "division by zero"
    except Exception as e:
        return f"other error: {e}"
    else:
        return result
    finally:
        print("finally runs for", repr(text))
print(safe_div("5"), safe_div("x"), safe_div("0"))
"""),
("code", r"""
import re, sys, subprocess
text = "mail kc@gmail.com or s.s@iitb.ac.in"
print(re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text))
print(re.sub(r"\d+", "#", "a1b22"), re.search(r"(\w+)@(\w+)", text).groups())
print(sys.argv[0][-20:])
r = subprocess.run(["echo", "hello from a child process"], capture_output=True, text=True)
print(r.returncode, r.stdout.strip())
"""),
("md", r"""
## 8. Classes
"""),
("code", r"""
class Student:
    college = "IIT Bombay"                 # class variable, shared

    def __init__(self, name, marks):
        self.name = name                   # instance variables
        self.marks = list(marks)

    def __str__(self):  return f"{self.name} ({self.college})"
    def __len__(self):  return len(self.marks)
    def __getitem__(self, i): return self.marks[i]
    def average(self):  return sum(self.marks) / len(self.marks)

s1, s2 = Student("Sanidhya", [90, 95]), Student("Asha", [80])
print(s1, len(s1), s1[0], s1.average())
Student.college = "IITB"; print(s1, s2)    # class variable change is seen by all objects
"""),
("md", r"""
## 9. Exercises

1. Count word frequencies in a sentence with a dict, then print the 3 most common (use `sorted` with `key`).
2. Write `flatten(nested)` for a list of lists of any depth (recursion).
3. Explain, then check: after `x = [[1, 2]] * 2; x[0].append(3)`, what is `x`?
"""),
("code", r"""
# 1
sentence = "the cat and the hat and the bat"
freq = {}
for w_ in sentence.split():
    freq[w_] = freq.get(w_, 0) + 1
print(sorted(freq.items(), key=lambda kv: kv[1], reverse=True)[:3])
"""),
("code", r"""
# 2
def flatten(nested):
    out = []
    for item in nested:
        out.extend(flatten(item) if isinstance(item, list) else [item])
    return out
print(flatten([1, [2, [3, [4]], 5]]))
"""),
("code", r"""
# 3: both elements are the SAME inner list
x = [[1, 2]] * 2; x[0].append(3); print(x)
"""),
]
