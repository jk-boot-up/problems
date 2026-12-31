# 721. Accounts Merge — v2: Union–find on accounts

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

## Approach: Union–find on accounts

> Two accounts that share an email belong to one person: union them, then collect the emails of each group.

**Group by shared email.** Remember the first account that listed each email. When another account lists it again, union the two accounts. Afterwards
add every email to the list of its account's root and sort each list.

* Time: **O(E log E)** — `E` emails in total; sorting dominates.
* Space: **O(E)** — the email map and the groups.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0721/v2/AccountsMerge.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0721/v2/AccountsMergeTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-dfs-on-the-email-graph](../v1-dfs-on-the-email-graph/README.md): DFS on the email graph (`O(E log E)` time, `O(E)` space)
