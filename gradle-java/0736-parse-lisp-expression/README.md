# 736. Parse Lisp Expression

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Recursion &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/parse-lisp-expression/)

## Problem

Evaluate an expression: an integer; a variable (starts with a lowercase letter); `(add e1 e2)`; `(mult e1 e2)`; or `(let v1 e1 v2 e2 … e)`, which assigns the variables one after another and returns `e`. A variable has the value from the innermost scope.

**Example**
```
"(let x 2 (mult x (let x 3 y 4 (add x y))))" → 14
"(let x 3 x 2 x)"                            → 2
"(let x 1 y 2 x (add x y) (add x y))"        → 5
```

**Constraints**
* `1 <= expression.length <= 2000`; all results fit into an `int`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cut-into-parts-with-a-chain-of-scopes](v1-cut-into-parts-with-a-chain-of-scopes/README.md) | Cut into parts with a chain of scopes | `O(n · d)` | `O(n · d)` | [▶ animation](v1-cut-into-parts-with-a-chain-of-scopes/animation/index.html) |
| [v2-one-stack-of-values-per-variable](v2-one-stack-of-values-per-variable/README.md) | One stack of values per variable | `O(n)` | `O(n)` | [▶ animation](v2-one-stack-of-values-per-variable/animation/index.html) |
