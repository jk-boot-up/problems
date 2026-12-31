# 869. Reordered Power of 2 — v2: Compare digit counts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reordered-power-of-2/)

## Problem

Return whether the digits of `n` can be reordered, without a leading zero, to a power of two.

**Example**
```
n = 1  → true
n = 10 → false
```

**Constraints**
* `1 <= n <= 10^9`

## Approach: Compare digit counts

> A power of two can be formed exactly if it has the same digits.

**Signature.** Reordering does not change how often each digit occurs. Only 30 powers of two are possible. Pack the counts into one number: digit `d` adds `10^d`, so each decimal place holds one count (at most 9, or 10 zeros only for `10^9`, which no power of two can match). A power of two has no leading zero.

* Time: **O(log² n)** — 30 powers with at most ten digits each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0869/v2/ReorderedPowerOfTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0869/v2/ReorderedPowerOfTwoTest.java` | JUnit 6 tests |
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

* [v1-try-all-orders](../v1-try-all-orders/README.md): Try all orders (`O(d! · d)` time, `O(d)` space)
