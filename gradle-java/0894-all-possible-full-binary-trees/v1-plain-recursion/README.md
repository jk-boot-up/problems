# 894. All Possible Full Binary Trees — v1: Plain recursion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/all-possible-full-binary-trees/)

## Problem

In a full binary tree, every node has 0 or 2 children. Return all full binary trees with `n` nodes; all values are 0.

**Example**
```
n = 7 → 5 trees
n = 3 → [[0,0,0]]
```

**Constraints**
* `1 <= n <= 20`

## Approach: Plain recursion

> Split the nodes in all ways and build the subtrees anew each time.

**Straight from the definition.** The same sizes are requested again and again, but no table is needed.

* Time: **O(3^(n/2) + trees)** — repeated calls for equal sizes, plus the trees that are built.
* Space: **O(2^n)** — the trees.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0894/v1/FullBinaryTrees.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0894/v1/FullBinaryTreesTest.java` | JUnit 6 tests |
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

* [v2-build-from-smaller-sizes](../v2-build-from-smaller-sizes/README.md): Build from smaller sizes (`O(2^n)` time, `O(2^n)` space)
