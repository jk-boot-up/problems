# 687. Longest Univalue Path — v1: Measure at every node

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-univalue-path/)

## Problem

Return the length (number of **edges**) of the longest path in a binary tree where every node has the same value. The path need not pass
through the root.

**Example**
```
[5,4,5,1,1,null,5] → 2
[1,4,5,4,4,null,5] → 2
```

**Constraints**
* `0 <= n <= 10^4`

## Approach: Measure at every node

> Use each node as the highest point and measure both arms again.

**Direct translation.** The arm lengths of a node are computed from scratch, although they contain those of the children.

* Time: **O(n²)** — for a chain of equal values; O(n log n) for a balanced tree.
* Space: **O(h)** — recursion depth, up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0687/v1/LongestUnivaluePath.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0687/v1/LongestUnivaluePathTest.java` | JUnit 6 tests |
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

* [v2-dfs-returning-arm-lengths](../v2-dfs-returning-arm-lengths/README.md): DFS returning arm lengths (`O(n)` time, `O(h)` space)
