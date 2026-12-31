# 2466. Count Ways To Build Good Strings — v2: DP over the length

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

## Approach: DP over the length

> A string of length L ends with a block of zeros or a block of ones.

**Look at the last block.** `ways[L] = ways[L - zero] + ways[L - one]`, with `ways[0] = 1`. Both groups differ in the last character, so nothing is counted twice. Add up `ways[L]` for all allowed lengths.

* Time: **O(high)** — one step per length.
* Space: **O(high)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2466/v2/CountGoodStrings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2466/v2/CountGoodStringsTest.java` | JUnit 6 tests |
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

* [v1-build-every-string](../v1-build-every-string/README.md): Build every string (`O(2^high)` time, `O(high)` space)
