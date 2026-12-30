# 2038. Remove Colored Pieces if Both Neighbors are the Same Color

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-colored-pieces-if-both-neighbors-are-the-same-color/)

## Problem

Pieces with the colors `A` and `B` lie in a line. Alice may only remove an `A` whose two neighbours are both `A`, Bob only a `B` between two `B`; end pieces stay. Alice begins; who cannot move loses. Return whether Alice wins.

**Example**
```
"AAABABB"     → true
"AA"          → false
"ABBBBBBBAAA" → false
```

**Constraints**
* `1 <= colors.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-play-the-game](v1-play-the-game/README.md) | Play the game | `O(n²)` | `O(n)` | [▶ animation](v1-play-the-game/animation/index.html) |
| [v2-count-the-moves-of-both](v2-count-the-moves-of-both/README.md) | Count the moves of both | `O(n)` | `O(1)` | [▶ animation](v2-count-the-moves-of-both/animation/index.html) |
