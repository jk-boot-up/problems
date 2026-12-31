# 2269. Find the K-Beauty of a Number — v1: Cut substrings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-k-beauty-of-a-number/)

## Problem

Return how many substrings of length `k` of the number `num` are divisors of `num`. Leading zeros are allowed, 0 is not a divisor.

**Example**
```
num = 240, k = 2    → 2   (24, 40)
num = 430043, k = 2 → 2   (43 twice)
```

**Constraints**
* `1 <= num <= 10^9`, `1 <= k <= number of digits`

## Approach: Cut substrings

> Take each substring and convert it to a number.

**Direct translation.** `parseInt` ignores leading zeros.

* Time: **O(k · log num)** — `k` digits per window.
* Space: **O(log num)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2269/v1/KBeauty.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2269/v1/KBeautyTest.java` | JUnit 6 tests |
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

* [v2-cut-windows-with-modulo](../v2-cut-windows-with-modulo/README.md): Cut windows with modulo (`O(log num)` time, `O(1)` space)
