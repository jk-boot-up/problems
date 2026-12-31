# 78. Subsets — v2: Backtracking

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subsets/)

## Problem

Given an array of **unique** integers, return all possible subsets (the power set), in any order, without duplicates.

**Example**
```
[1,2,3] → [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

**Constraints**
* `1 <= nums.length <= 10`

## Approach: Backtracking

> Each element is either in or out; backtracking records the path at every node of the decision tree.

**Start index recursion.** Record the current path, then for each `i >= start` add `nums[i]`, recurse with `i + 1`, remove it.
Every subset is produced exactly once, in increasing index order.

* Time: **O(n · 2ⁿ)** — 2ⁿ subsets, each copied in O(n).
* Space: **O(n)** — the recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0078/v2/Subsets.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0078/v2/SubsetsTest.java` | JUnit 6 tests |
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

* [v1-bitmask-enumeration](../v1-bitmask-enumeration/README.md): Bitmask enumeration (`O(n · 2ⁿ)` time, `O(n)` space)
