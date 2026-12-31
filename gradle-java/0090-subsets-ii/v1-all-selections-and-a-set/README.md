# 90. Subsets II — v1: All selections and a set

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subsets-ii/)

## Problem

`nums` may contain duplicates. Return all **distinct** subsets, in any order.

**Example**
```
[1,2,2] → [[],[1],[1,2],[1,2,2],[2],[2,2]]
```

**Constraints**
* `1 <= nums.length <= 10`

## Approach: All selections and a set

> Build every subset as bits and drop repeated ones.

**Subsets with deduplication.** After sorting, equal subsets look the same, so a hash set recognizes them. The found subsets are sorted at the end, which gives the usual order: shorter ones before their extensions.

* Time: **O(n · 2ⁿ · n)** — all subsets, plus sorting them.
* Space: **O(n · 2ⁿ)** — the set with all subsets.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0090/v1/SubsetsII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0090/v1/SubsetsIITest.java` | JUnit 6 tests |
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

* [v2-sorted-backtracking-with-skips](../v2-sorted-backtracking-with-skips/README.md): Sorted backtracking with skips (`O(n · 2ⁿ)` time, `O(n)` space)
