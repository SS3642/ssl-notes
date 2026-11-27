CELLS = [
("md", r"""
# NumPy in Detail

**SSL Handbook companion notebook 02** · Compiled by Sanidhya Saraf

A refresher that starts from my SSL notes and goes all the way to the parts that are easy to forget: **views versus copies, fancy indexing shapes, the `axis` argument and broadcasting**.

| Part | Topics |
|---|---|
| 1 | What an array is: dtype, shape, strides |
| 2 | Creating arrays |
| 3 | Indexing: basic, boolean, fancy, `np.where` |
| 4 | Views versus copies |
| 5 | Reshaping and axes |
| 6 | Broadcasting (rules, drawings, common patterns, pitfalls) |
| 7 | Ufuncs and aggregations with `axis` / `keepdims` |
| 8 | Joining and splitting |
| 9 | Linear algebra and `polyfit` |
| 10 | Random numbers |
| 11 | Vectorisation patterns (replace loops) |
| 12 | Exercises |
"""),
("code", r"""
import numpy as np
np.set_printoptions(precision=3, suppress=True)
print("numpy", np.__version__)
"""),
("md", r"""
## 1. What an array is

One contiguous block of memory, a **dtype** (every element has the same type), a **shape**, and **strides** (bytes to jump to move one step along each axis). Many operations only change shape and strides, which is why they are free and return *views*.
"""),
("code", r"""
a = np.arange(12, dtype=np.int64).reshape(3, 4)
print(a)
print("ndim", a.ndim, "| shape", a.shape, "| size", a.size, "| dtype", a.dtype, "| strides", a.strides)
print("a.T strides:", a.T.strides, "-> transpose just swaps strides, no data moves")
"""),
("code", r"""
print(np.array([1, 2.5, 3]).dtype)            # mixed int/float -> float64 (one common dtype)
print(np.array([1, "a"]).dtype)               # everything becomes a string
print(np.array([True, False, True], dtype="i4"))   # bool -> 1/0, as a 32-bit int
print(np.array(["apple", "kiwi"]).dtype)      # <U5: unicode, max length 5
print(np.array([1, 2, 3, 4], ndmin=5).shape)
"""),
("md", r"""
## 2. Creating arrays

| Call | Result |
|---|---|
| `np.zeros((2, 3))`, `np.ones((3, 4))`, `np.full((2, 2), 7)` | shape is a tuple |
| `np.eye(3, 5)` | arguments, not a tuple |
| `np.arange(10, 20, 2)` | stop excluded |
| `np.linspace(10, 20, 5)` | both ends included, 5 values |
| `np.diag([1, 2, 3])` / `np.diag(M)` | build diagonal matrix / extract diagonal |
| `np.zeros_like(a)`, `np.ones_like(a)` | same shape and dtype as `a` |
"""),
("code", r"""
print(np.arange(10, 20, 2), np.linspace(10, 20, 5))
print(np.eye(3, 5, dtype=int))
print(np.diag([1, 2, 3]), np.diag(np.arange(9).reshape(3, 3)))
"""),
("md", r"""
## 3. Indexing

### 3.1 Basic indexing and slicing
"""),
("code", r"""
m = np.arange(1, 21).reshape(4, 5)
print(m)
print("m[1, 2] =", m[1, 2])
print("m[0:2, 1:4] =\n", m[0:2, 1:4])
print("m[:, 1] (1-D)  =", m[:, 1], m[:, 1].shape)
print("m[:, 1:2] (2-D) =\n", m[:, 1:2], m[:, 1:2].shape)
print("m[::-1, ::2] =\n", m[::-1, ::2])
"""),
("code", r"""
t = np.arange(24).reshape(2, 3, 4)
print(t[..., 2])                 # same as t[:, :, 2]
for block in t:                  # iterates over axis 0: 2-D blocks
    print(block.shape)
for idx, v in np.ndenumerate(np.array([[5, 6], [7, 8]])):
    print(idx, v)
"""),
("md", r"""
### 3.2 Boolean masks

A comparison gives a boolean array of the same shape. Indexing with it returns the selected elements as a **flat 1-D copy**. Combine with `&`, `|`, `~` and parentheses.
"""),
("code", r"""
print(m > 12)
print(m[m > 12])
print(m[(m % 2 == 0) & (m > 10)])
m2 = m.copy(); m2[m2 > 12] = 0      # assignment through a mask works in place
print(m2)
"""),
("md", r"""
### 3.3 Fancy (integer-array) indexing

The result has the **shape of the index array**, followed by the axes you did not index.
"""),
("code", r"""
print(m[[0, 2]])                   # rows 0 and 2
print(m[[0, 2], [1, 4]])           # paired: elements (0,1) and (2,4)
print(m[np.ix_([0, 2], [1, 4])])   # all combinations: a 2x2 block
arr = np.arange(10).reshape(5, 2)
idx = np.array([[0, 1, 2], [3, 4, 0], [1, 1, 1]])
print("arr[idx].shape =", arr[idx].shape, "-> (3, 3) from idx, then the remaining axis of size 2")
"""),
("md", r"""
### 3.4 `np.where`

| Form | Returns |
|---|---|
| `np.where(cond)` | a tuple of index arrays, one per axis |
| `np.where(cond, x, y)` | element-wise if/else (all three broadcast together) |
"""),
("code", r"""
x = np.arange(9).reshape(3, 3)
rows, cols = np.where(x < 5)
print(rows, cols, "-> x[rows, cols] =", x[rows, cols])
print(np.where(x > 4, x, -x))
r, c = np.indices(x.shape)
print(np.where(r >= c, x, 0), "\n(same as np.tril(x))")
"""),
("md", r"""
## 4. Views versus copies

| Gives a **view** (shares memory) | Gives a **copy** |
|---|---|
| basic slicing `a[1:3, :]` | fancy indexing `a[[0, 2]]` |
| `a.view()`, `reshape`, `.T`, `ravel()` (when possible) | boolean indexing `a[a > 0]` |
| `np.expand_dims`, `squeeze`, `a[None]` | `a.copy()`, `flatten()`, `astype()` |

`b = a` is neither: it is the **same object** with another name.
"""),
("code", r"""
a = np.arange(10)
s = a[2:5];      s[0] = 99          # view: changes a
f = a[[1, 2]];   f[0] = -1          # copy: a unchanged
print(a)
print("s.base is a:", s.base is a, "| f.base is None:", f.base is None)
print("shares memory:", np.shares_memory(a, s), np.shares_memory(a, f))
"""),
("code", r"""
z = np.array([1, 2, 3, 4, 5], ndmin=5)
print(z.base, z.flags.owndata, "<- ndmin built a 1-D array first, then returned a 5-D view of it")
x = np.arange(6).reshape(2, 3)
print("flatten copies:", x.flatten().base is None, "| ravel shares:", np.shares_memory(x, x.ravel()))
"""),
("code", r"""
v = np.arange(10).reshape(2, 5)            # a view of the arange
try:
    v.resize((5, 5))
except ValueError as e:
    print("resize on a view:", e)
own = np.arange(4); own.resize((2, 3)); print(own)        # in place, pads with 0
print(np.resize(np.arange(3), (2, 4)))                     # function version: copy, repeats data
"""),
("md", r"""
> **Pitfall.** A slice you keep around (for example the first rows of a big array) keeps the **whole** original array alive in memory, and writing into it changes the original. Use `.copy()` when you want independence.

## 5. Reshaping and axes
"""),
("code", r"""
a1 = np.arange(12)
print(a1.reshape(3, 4).shape, a1.reshape(-1, 6).shape, a1.reshape(2, -1, 3).shape)
t = np.zeros((2, 3, 4))
print("T:", t.T.shape, "| transpose(0, 2, 1):", t.transpose(0, 2, 1).shape, "| swapaxes(0, 2):", t.swapaxes(0, 2).shape)
print("expand_dims axis 0:", np.expand_dims(a1, 0).shape, "| a1[:, None]:", a1[:, None].shape, "| squeeze:", np.zeros((1, 3, 1)).squeeze().shape)
"""),
("md", r"""
**How to think about `axis`.** `axis=k` means "the operation runs along axis k, and that axis disappears". For a 2-D array, `axis=0` runs down the rows, leaving one value **per column**; `axis=1` runs across columns, leaving one value **per row**.
"""),
("code", r"""
m = np.array([[1, 5, 2], [3, 7, 4]])
print("sum axis 0 (per column):", m.sum(axis=0))
print("sum axis 1 (per row):   ", m.sum(axis=1))
print("keepdims shape:", m.sum(axis=1, keepdims=True).shape)
print("median per column:", np.median(m, axis=0))
"""),
("md", r"""
## 6. Broadcasting

**Rule.** Line the shapes up **on the right**. Each pair of sizes must be **equal or contain a 1**. Missing leading axes count as 1. Size-1 axes are stretched (virtually, no copying).

```
A      (4, 3)        A      (4, 1)       A      (4, 3)
B         (3,)       B         (4,)      B         (4,)
---------------      --------------      --------------
result (4, 3)        result (4, 4)       error: 3 vs 4
```
"""),
("code", r"""
col = np.array([1, 2, 3, 4]).reshape(4, 1)
row = np.array([1, 4, 5, 6])
print(col + row)          # (4,1) + (4,) -> (4,4): the picture from my notes
"""),
("code", r"""
def bshape(*shapes):
    try:
        return np.broadcast_shapes(*shapes)
    except ValueError as e:
        return "error"
for s in [((4, 3), (3,)), ((4, 1), (1, 4)), ((4, 1), (4,)), ((2, 3, 4), (3, 1)), ((4, 3), (4,)), ((8, 1, 6, 1), (7, 1, 5))]:
    print(f"{str(s[0]):>12} with {str(s[1]):<10} -> {bshape(*s)}")
"""),
("md", r"""
### Common broadcasting patterns
"""),
("code", r"""
rng = np.random.default_rng(0)
X = rng.normal(5, 2, size=(6, 3))           # 6 samples, 3 features

Xc = X - X.mean(axis=0)                      # (6,3) - (3,)  : centre each column
Xz = Xc / X.std(axis=0)                      # standardise each column
P = X / X.sum(axis=1, keepdims=True)         # (6,3) / (6,1) : each row sums to 1
print(Xc.mean(axis=0).round(10), Xz.std(axis=0), P.sum(axis=1))
"""),
("code", r"""
pts = rng.integers(0, 10, size=(5, 2)).astype(float)       # 5 points in 2-D
diff = pts[:, None, :] - pts[None, :, :]                   # (5,1,2) - (1,5,2) -> (5,5,2)
D = np.sqrt((diff ** 2).sum(axis=-1))                      # all pairwise distances, no loops
print(D.round(2))
"""),
("code", r"""
x = np.arange(1, 6)
print(np.outer(x, x))                          # multiplication table
print((x[:, None] * x[None, :] == np.outer(x, x)).all())   # same thing via broadcasting
"""),
("md", r"""
> **Pitfall: forgetting `keepdims`.** `X / X.sum(axis=1)` has shapes `(n, d) / (n,)`. The `(n,)` is treated as `(1, n)`, so it divides **columns** by **row sums**. It errors if `n != d`, and silently gives nonsense when the matrix is square.
"""),
("code", r"""
S = np.array([[1., 3.], [2., 6.]])          # row sums 4 and 8
print("wrong:", S / S.sum(axis=1))
print("right:", S / S.sum(axis=1, keepdims=True))
"""),
("md", r"""
## 7. Ufuncs and aggregations
"""),
("code", r"""
a = np.array([1.0, 4.0, 9.0])
print(np.sqrt(a), np.exp([0, 1]), np.log(a), np.abs([-2, 3]), a ** 2, np.e ** np.array([0, 1]))
v = np.array([3, 1, 4, 1, 5, 9, 2, 6])
print("sum", v.sum(), "mean", v.mean(), "std", v.std().round(3), "argmax", v.argmax(), "prod", v.prod())
print("cumsum", np.cumsum(v), "| diff", np.diff(v))
print("unique", np.unique(v, return_counts=True))
print("any > 8:", np.any(v > 8), "| all > 0:", np.all(v > 0))
print("sorted copy", np.sort(v), "| argsort", np.argsort(v))
print(np.sort(np.array([[3, 1, 2], [9, 7, 8]])), "<- 2-D sort works on each row (last axis)")
"""),
("md", r"""
## 8. Joining and splitting

`concatenate` joins along an **existing** axis. `stack` creates a **new** axis.
"""),
("code", r"""
a, b = np.ones((2, 3)), np.zeros((2, 3))
print(np.concatenate((a, b)).shape, np.concatenate((a, b), axis=1).shape)
print(np.stack((a, b), axis=0).shape, np.stack((a, b), axis=1).shape, np.stack((a, b), axis=2).shape)
print(np.vstack((a, b)).shape, np.hstack((a, b)).shape)
print(np.split(np.arange(9), 3))
print(np.array_split(np.arange(7), 3))       # unequal parts allowed
print([p.shape for p in np.split(np.arange(12).reshape(3, 4), 2, axis=1)])
"""),
("md", r"""
## 9. Linear algebra
"""),
("code", r"""
A = np.array([[2., 1.], [1., 3.]]); bvec = np.array([3., 5.])
print("A @ A =\n", A @ A, "\nA * A (element-wise) =\n", A * A)
print("solve:", np.linalg.solve(A, bvec), "| det:", np.linalg.det(A).round(3), "| inv:\n", np.linalg.inv(A))
vals, vecs = np.linalg.eig(A); print("eigenvalues:", vals)
x = np.array([0, 1, 2, 3, 4.]); y = 2 * x + 1 + np.array([0.1, -0.1, 0.05, 0, -0.05])
print("polyfit slope, intercept:", np.polyfit(x, y, 1))
"""),
("md", r"""
## 10. Random numbers

The legacy API (`np.random.seed`, `np.random.rand`) is what the course used. New code should use a `Generator`: it is reproducible without global state.
"""),
("code", r"""
np.random.seed(42); print(np.random.rand(2, 3)); print(np.random.randint(50, size=(2, 4)))
rng = np.random.default_rng(42)
print(rng.random((2, 3))); print(rng.integers(0, 50, size=(2, 4))); print(rng.choice([10, 20, 30, 40, 50], size=5))
print(rng.normal(0, 1, 5), rng.permutation(5))
"""),
("md", r"""
## 11. Vectorisation patterns

| Loop idea | NumPy |
|---|---|
| `if x > t: y = a else: y = b` per element | `np.where(x > t, a, b)` |
| count elements satisfying a condition | `(cond).sum()` |
| running total | `np.cumsum` |
| previous element | `x[:-1]` vs `x[1:]` or `np.diff` |
| every pair (i, j) | broadcasting with `[:, None]` and `[None, :]` |
| group sums by integer labels | `np.bincount(labels, weights=values)` |
"""),
("code", r"""
prices = np.array([100, 101, 99, 102, 105, 104.])
ret = prices[1:] / prices[:-1] - 1                  # simple returns without a loop
print(ret.round(4), "| up days:", (ret > 0).sum())
labels = np.array([0, 1, 0, 2, 1, 0]); vals = np.array([5, 3, 2, 7, 1, 1.])
print("sum per label:", np.bincount(labels, weights=vals))
"""),
("md", r"""
## 12. Exercises

1. Make a 5x5 array with 1 on the border and 0 inside (no loops).
2. Given `X` of shape (100, 3), return the rows whose **every** feature is above its column mean.
3. Normalise each row of a random (4, 6) matrix to unit length (L2 norm).
4. For `v = np.arange(10)`, replace every odd number by `-1` **in place**, and make sure a slice taken earlier sees the change.
"""),
("code", r"""
# 1
B = np.ones((5, 5), dtype=int); B[1:-1, 1:-1] = 0; print(B)
"""),
("code", r"""
# 2
X = np.random.default_rng(1).normal(size=(100, 3))
sel = X[(X > X.mean(axis=0)).all(axis=1)]
print(sel.shape, (sel > X.mean(axis=0)).all())
"""),
("code", r"""
# 3
M = np.random.default_rng(2).normal(size=(4, 6))
U = M / np.linalg.norm(M, axis=1, keepdims=True)
print(np.linalg.norm(U, axis=1))
"""),
("code", r"""
# 4
v = np.arange(10); first_half = v[:5]          # a view
v[v % 2 == 1] = -1
print(v, first_half)
"""),
]
