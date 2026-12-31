# 2791. Count Paths That Can Form a Palindrome in a Tree — v1: Compare all pairs of masks

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-paths-that-can-form-a-palindrome-in-a-tree/)

## Problem

A tree is given by `parent`; `s[i]` is the letter on the edge from `i` to its parent. Return the number of pairs `u < v` for which the letters on the path between them can be rearranged into a palindrome.

**Example**
```
parent = [-1,0,0,1,1,2], s = "acaabc" → 8
parent = [-1,0,0,0,0], s = "aaaaa"    → 10
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Compare all pairs of masks

> Compute the masks and test every pair of nodes.

**Without a map.** `x & (x - 1)` removes the lowest 1 bit; the result is 0 if there was at most one.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the masks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2791/v1/PalindromePaths.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2791/v1/PalindromePathsTest.java` | JUnit 6 tests |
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

* [v2-letter-parity-from-the-root](../v2-letter-parity-from-the-root/README.md): Letter parity from the root (`O(26 · n)` time, `O(n)` space)
