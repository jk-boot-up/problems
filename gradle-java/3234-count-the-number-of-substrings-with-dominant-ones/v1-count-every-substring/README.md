# 3234. Count the Number of Substrings With Dominant Ones — v1: Count every substring

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-substrings-with-dominant-ones/)

## Problem

A binary string has dominant ones if its number of ones is at least the square of its number of zeros. Return how many substrings have dominant ones.

**Example**
```
"00011"  → 5
"101101" → 16
```

**Constraints**
* `1 <= s.length <= 4 * 10^4`

## Approach: Count every substring

> Extend from each start and keep both counts.

**Brute force.** One more character changes only one of the two counts.

* Time: **O(n²)** — all substrings.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3234/v1/DominantOnes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3234/v1/DominantOnesTest.java` | JUnit 6 tests |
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

* [v2-jump-from-zero-to-zero](../v2-jump-from-zero-to-zero/README.md): Jump from zero to zero (`O(n · √n)` time, `O(n)` space)
