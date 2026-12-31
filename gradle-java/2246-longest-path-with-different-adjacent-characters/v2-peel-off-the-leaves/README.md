# 2246. Longest Path With Different Adjacent Characters — v2: Peel off the leaves

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-path-with-different-adjacent-characters/)

## Problem

A tree with root 0 is given by `parent`; `s[i]` is the letter of node `i`. Return the number of nodes on the longest path on which neighbouring nodes have different letters.

**Example**
```
parent = [-1,0,0,1,1,2], s = "abacbe" → 3
parent = [-1,0,0,0], s = "aabc"       → 3
```

**Constraints**
* up to `10^5` nodes

## Approach: Peel off the leaves

> Process children before parents and keep the longest chain of each node.

**Leaves first.** Count the open children of each node. A node without open children is finished: `chain` is the length of the longest downward path that starts there. If its parent has a different letter, this chain can be joined with the best one that arrived there before; the sum is a complete path through the parent. No recursion, so deep trees are no problem.

* Time: **O(n)** — each node once.
* Space: **O(n)** — chains and counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2246/v2/LongestDifferentPath.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2246/v2/LongestDifferentPathTest.java` | JUnit 6 tests |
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

* [v1-depth-first-search](../v1-depth-first-search/README.md): Depth-first search (`O(n)` time, `O(n)` space)
