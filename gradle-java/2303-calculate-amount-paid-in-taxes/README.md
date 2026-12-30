# 2303. Calculate Amount Paid in Taxes

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/calculate-amount-paid-in-taxes/)

## Problem

`brackets[i] = [upper, percent]`, sorted by upper limit: the income above the previous limit and up to `upper` is taxed with `percent`. Return the tax for `income`.

**Example**
```
[[3,50],[7,10],[12,25]], income = 10 → 2.65   (1.5 + 0.4 + 0.75)
[[1,0],[4,25],[5,50]], income = 2    → 0.25
```

**Constraints**
* up to `100` brackets, `income <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-changes-of-the-rate](v1-changes-of-the-rate/README.md) | Changes of the rate | `O(b)` | `O(1)` | [▶ animation](v1-changes-of-the-rate/animation/index.html) |
| [v2-bracket-by-bracket](v2-bracket-by-bracket/README.md) | Bracket by bracket | `O(b)` | `O(1)` | [▶ animation](v2-bracket-by-bracket/animation/index.html) |
