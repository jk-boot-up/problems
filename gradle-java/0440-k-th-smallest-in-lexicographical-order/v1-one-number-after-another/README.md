# 440. K-th Smallest in Lexicographical Order — v1: One number after another

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-th-smallest-in-lexicographical-order/)

## Problem

Return the `k`-th smallest number from 1 to `n` when the numbers are ordered like words in a dictionary.

**Example**
```
n = 13, k = 2 → 10   (1, 10, 11, 12, 13, 2, 3, …)
n = 1, k = 1  → 1
```

**Constraints**
* `1 <= k <= n <= 10^9`

## Approach: One number after another

> Compute the next number in dictionary order k - 1 times.

**Successor.** The next number is `10x` if it exists. Otherwise go to `x + 1`; if `x` ends with 9 or equals `n`, first go up to the shorter prefix.

* Time: **O(k)** — amortized constant work per step.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0440/v1/KthLexicographical.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0440/v1/KthLexicographicalTest.java` | JUnit 6 tests |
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

* [v2-skip-whole-subtrees](../v2-skip-whole-subtrees/README.md): Skip whole subtrees (`O(log² n)` time, `O(1)` space)
