# 2466. Count Ways To Build Good Strings — v1: Build every string

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-ways-to-build-good-strings/)

## Problem

Start with an empty string and repeatedly append either `zero` characters `0` or `one` characters `1`. Return how many different strings of length between `low` and `high` can be built, modulo `10^9 + 7`.

**Example**
```
low = 3, high = 3, zero = 1, one = 1 → 8
low = 2, high = 3, zero = 1, one = 2 → 5
```

**Constraints**
* `1 <= low <= high <= 10^5`, `1 <= zero, one <= low`

## Approach: Build every string

> Append both kinds of blocks recursively and count allowed lengths.

**Recursion on the length.** From a string of some length, branch into two longer ones; stop beyond `high`.

* Time: **O(2^high)** — two choices per block.
* Space: **O(high)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2466/v1/CountGoodStrings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2466/v1/CountGoodStringsTest.java` | JUnit 6 tests |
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

* [v2-dp-over-the-length](../v2-dp-over-the-length/README.md): DP over the length (`O(high)` time, `O(high)` space)
