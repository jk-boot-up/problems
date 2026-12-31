# 96. Unique Binary Search Trees — v1: Recursion over the root

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-binary-search-trees/)

## Problem

Return the number of structurally unique BSTs that store exactly the values `1..n`.

**Example**
```
n = 3 → 5,   n = 1 → 1
```

**Constraints**
* `1 <= n <= 19`

## Approach: Recursion over the root

> Choose each value as the root and multiply the numbers of both sides.

**Direct translation.** With root `r`, there are `r - 1` smaller and `n - r` larger values. Every left tree can be combined with every right tree. The same sizes are computed again and again.

* Time: **O(3ⁿ)** — the calls triple with each further value.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0096/v1/UniqueBSTs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0096/v1/UniqueBSTsTest.java` | JUnit 6 tests |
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

* [v2-catalan-dp](../v2-catalan-dp/README.md): Catalan DP (`O(n²)` time, `O(n)` space)
* [v3-catalan-formula](../v3-catalan-formula/README.md): Catalan formula (`O(n)` time, `O(1)` space)
