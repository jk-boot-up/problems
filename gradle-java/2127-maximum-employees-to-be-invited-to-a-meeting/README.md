# 2127. Maximum Employees to Be Invited to a Meeting

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-employees-to-be-invited-to-a-meeting/)

## Problem

Employee `i` only comes if seated next to `favorite[i]` at one round table. Return the largest number of employees that can be invited.

**Example**
```
[2,2,1,2]   → 3
[1,2,0]     → 3
[3,0,1,4,1] → 4
```

**Constraints**
* `2 <= n <= 10^5`, `favorite[i] != i`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-follow-the-chain-from-every-person](v1-follow-the-chain-from-every-person/README.md) | Follow the chain from every person | `O(n²)` | `O(n)` | [▶ animation](v1-follow-the-chain-from-every-person/animation/index.html) |
| [v2-long-cycles-or-pairs-with-chains](v2-long-cycles-or-pairs-with-chains/README.md) | Long cycles or pairs with chains | `O(n)` | `O(n)` | [▶ animation](v2-long-cycles-or-pairs-with-chains/animation/index.html) |
