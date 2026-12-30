# 2241. Design an ATM Machine

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-an-atm-machine/)

## Problem

A machine holds notes of 20, 50, 100, 200 and 500 dollars. `deposit(banknotesCount)` adds notes in this order. `withdraw(amount)` always prefers larger notes and returns the number of notes of each kind, or `[-1]` if this does not work out; then no notes are taken.

**Example**
```
deposit([0,0,1,2,1]), withdraw(600) → [0,0,1,0,1]
deposit([0,1,0,1,1]), withdraw(600) → [-1]
withdraw(550) → [0,1,0,0,1]
```

**Constraints**
* up to `5000` calls, counts and amounts up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-note-after-the-other](v1-one-note-after-the-other/README.md) | One note after the other | `O(A / 20)` | `O(1)` | [▶ animation](v1-one-note-after-the-other/animation/index.html) |
| [v2-divide-by-each-note](v2-divide-by-each-note/README.md) | Divide by each note | `O(1)` | `O(1)` | [▶ animation](v2-divide-by-each-note/animation/index.html) |
