# 649. Dota2 Senate

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/dota2-senate/)

## Problem

Senators from parties `R` and `D` act in order, round after round. Each active senator bans one opponent from all future rounds. When only
one party has active senators, it wins. Return `"Radiant"` or `"Dire"`.

**Example**
```
"RD" → "Radiant",   "RDD" → "Dire"
```

**Constraints**
* `1 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-strike-out-the-next-opponent](v1-strike-out-the-next-opponent/README.md) | Strike out the next opponent | `O(n²)` | `O(n)` | [▶ animation](v1-strike-out-the-next-opponent/animation/index.html) |
| [v2-two-queues-by-turn-order](v2-two-queues-by-turn-order/README.md) | Two queues by turn order | `O(n)` | `O(n)` | [▶ animation](v2-two-queues-by-turn-order/animation/index.html) |
