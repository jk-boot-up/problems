# 2081. Sum of k-Mirror Numbers — v1: Test every number

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-k-mirror-numbers/)

## Problem

A `k`-mirror number is a palindrome both in base 10 and in base `k`. Return the sum of the `n` smallest ones.

**Example**
```
k = 2, n = 5  → 25   (1, 3, 5, 7, 9)
k = 3, n = 7  → 499  (1, 2, 4, 8, 121, 151, 212)
```

**Constraints**
* `2 <= k <= 9`, `1 <= n <= 30`

## Approach: Test every number

> Count up and test both bases.

**Brute force.** Testing base `k` first is just as good. For the largest inputs, the numbers reach billions.

* Time: **O(V log V)** — all numbers up to the largest one found.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2081/v1/MirrorNumbers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2081/v1/MirrorNumbersTest.java` | JUnit 6 tests |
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

* [v2-generate-decimal-palindromes](../v2-generate-decimal-palindromes/README.md): Generate decimal palindromes (`O(√V · log V)` time, `O(1)` space)
