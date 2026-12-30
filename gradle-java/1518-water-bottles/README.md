# 1518. Water Bottles

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/water-bottles/)

## Problem

You have `numBottles` full bottles. `numExchange` empty ones can be exchanged for a full one. Return how many bottles you can drink.

**Example**
```
9, 3  → 13
15, 4 → 19
```

**Constraints**
* `1 <= numBottles <= 100`, `2 <= numExchange <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-simulate-the-exchanges](v1-simulate-the-exchanges/README.md) | Simulate the exchanges | `O(log n)` | `O(1)` | [▶ animation](v1-simulate-the-exchanges/animation/index.html) |
| [v2-each-exchange-costs-x-1-bottles](v2-each-exchange-costs-x-1-bottles/README.md) | Each exchange costs x − 1 bottles | `O(1)` | `O(1)` | [▶ animation](v2-each-exchange-costs-x-1-bottles/animation/index.html) |
