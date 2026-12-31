# 700. Search in a Binary Search Tree — v1: Recursion

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/search-in-a-binary-search-tree/)

## Problem

Return the subtree rooted at the node whose value is `val` in a BST, or `null` if it does not exist.

**Example**
```
root = [4,2,7,1,3], val = 2 → [2,1,3],   val = 5 → null
```

**Constraints**
* `1 <= n <= 5000`

## Approach: Recursion

> Ask the child on the correct side.

**Short form.** A missing node or a hit ends the search. Otherwise, only one of the two children can contain the value.

* Time: **O(h)** — one way down; up to `n` for a chain.
* Space: **O(h)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0700/v1/SearchInBST.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0700/v1/SearchInBSTTest.java` | JUnit 6 tests |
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

* [v2-iterative-descent](../v2-iterative-descent/README.md): Iterative descent (`O(h)` time, `O(1)` space)
