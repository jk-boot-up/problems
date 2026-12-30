# 721. Accounts Merge

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/accounts-merge/)

## Problem

`accounts[i]` is a name followed by emails. Accounts that share an email belong to the same person (equal names alone prove nothing). Merge them and
return each person's name followed by their emails in sorted order.

**Example**
```
[[John, johnsmith@, john_newyork@], [John, johnsmith@, john00@], [Mary, mary@], [John, johnnybravo@]]
→ [[John, john00@, john_newyork@, johnsmith@], [Mary, mary@], [John, johnnybravo@]]
```

**Constraints**
* `1 <= accounts.length <= 1000`, `2 <= accounts[i].length <= 10`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dfs-on-the-email-graph](v1-dfs-on-the-email-graph/README.md) | DFS on the email graph | `O(E log E)` | `O(E)` | [▶ animation](v1-dfs-on-the-email-graph/animation/index.html) |
| [v2-union-find-on-accounts](v2-union-find-on-accounts/README.md) | Union–find on accounts | `O(E log E)` | `O(E)` | [▶ animation](v2-union-find-on-accounts/animation/index.html) |
