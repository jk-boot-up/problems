# 1366. Rank Teams by Votes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rank-teams-by-votes/)

## Problem

Each vote ranks all teams from best to worst. The team with the most first places wins; ties are broken by second places, and so on; if everything ties, alphabetically. Return the teams in order.

**Example**
```
["ABC","ACB","ABC","ACB","ACB"] → "ACB"
["WXYZ","XYZW"]                 → "XWYZ"
```

**Constraints**
* up to `1000` votes with up to 26 teams

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stable-sort-from-the-last-place](v1-stable-sort-from-the-last-place/README.md) | Stable sort from the last place | `O(v · n + n² log n)` | `O(n²)` | [▶ animation](v1-stable-sort-from-the-last-place/animation/index.html) |
| [v2-sort-by-vote-counts](v2-sort-by-vote-counts/README.md) | Sort by vote counts | `O(v · n + n² log n)` | `O(n²)` | [▶ animation](v2-sort-by-vote-counts/animation/index.html) |
