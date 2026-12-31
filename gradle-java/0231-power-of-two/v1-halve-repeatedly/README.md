# 231. Power of Two — v1: Halve repeatedly

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/power-of-two/)

## Problem

Return `true` if `n` is a power of two, that is `n == 2^x` for some integer `x >= 0`.

**Example**
```
1  → true   (2^0)
16 → true
3  → false
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`

## Approach: Halve repeatedly

> Divide by 2 as long as the number is even; 1 must be left.

**Direct test.** Every power of two consists only of factors 2. Zero must be excluded, because it stays even forever.

* Time: **O(log n)** — at most 31 divisions.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0231/v1/PowerOfTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0231/v1/PowerOfTwoTest.java` | JUnit 6 tests |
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

* [v2-clear-the-lowest-set-bit](../v2-clear-the-lowest-set-bit/README.md): Clear the lowest set bit (`O(1)` time, `O(1)` space)
