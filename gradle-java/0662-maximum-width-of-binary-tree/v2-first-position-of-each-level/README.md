# 662. Maximum Width of Binary Tree — v2: First position of each level

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-width-of-binary-tree/)

## Problem

The width of a level is the number of positions between its leftmost and rightmost non-null nodes, counting the null positions in between
as they would appear in a complete tree. Return the maximum width over all levels (it fits in 32 bits).

**Example**
```
[1,3,2,5,3,null,9]               → 4
[1,3,2,5,null,null,9,6,null,7]   → 7
```

**Constraints**
* `1 <= n <= 3000`

## Approach: First position of each level

> A depth-first search compares each node with the leftmost node of its level.

**Recursion with positions.** Children of position `p` get `2p` and `2p + 1`. The left child is visited first, so the first node seen on a level is its leftmost one. Subtracting this first position on each level keeps the numbers small.

* Time: **O(n)** — each node is visited once.
* Space: **O(h)** — recursion depth and one entry per level; up to `n` for a chain.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0662/v2/MaximumWidth.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0662/v2/MaximumWidthTest.java` | JUnit 6 tests |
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

* [v1-bfs-with-position-indices](../v1-bfs-with-position-indices/README.md): BFS with position indices (`O(n)` time, `O(w)` space)
