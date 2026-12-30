# 2029. Stone Game IX

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stone-game-ix/)

## Problem

Alice and Bob remove one stone in turn; Alice begins. Whoever makes the sum of all removed stones divisible by 3 loses. If no stones are left, Bob wins. Both play perfectly. Return whether Alice wins.

**Example**
```
[2,1]       → true
[2]         → false
[5,1,2,4,3] → false
```

**Constraints**
* up to `10^5` stones

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-play-all-games](v1-play-all-games/README.md) | Play all games | `O(n³)` | `O(n³)` | [▶ animation](v1-play-all-games/animation/index.html) |
| [v2-only-the-remainders-count](v2-only-the-remainders-count/README.md) | Only the remainders count | `O(n)` | `O(1)` | [▶ animation](v2-only-the-remainders-count/animation/index.html) |
