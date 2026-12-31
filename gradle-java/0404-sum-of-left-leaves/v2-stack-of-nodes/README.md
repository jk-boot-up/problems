# 404. Sum of Left Leaves — v2: Stack of nodes

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-left-leaves/)

## Problem

Return the sum of all **left leaves**: leaves that are the left child of their parent.

**Example**
```
[3,9,20,null,null,15,7] → 24   (9 + 15)
[1]                     → 0
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Stack of nodes

> Look at the left child of every node.

**Iterative.** The parent knows which child is on the left, so no flag is necessary. A left child without children of its own is added.

* Time: **O(n)** — every node once.
* Space: **O(h)** — the stack holds at most one waiting node per level, up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0404/v2/SumOfLeftLeaves.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0404/v2/SumOfLeftLeavesTest.java` | JUnit 6 tests |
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

* [v1-dfs-with-an-is-left-flag](../v1-dfs-with-an-is-left-flag/README.md): DFS with an is-left flag (`O(n)` time, `O(h)` space)
