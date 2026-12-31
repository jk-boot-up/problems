# 2145. Count the Hidden Sequences — v2: Width of the sequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-hidden-sequences/)

## Problem

`differences[i]` is the difference between neighbouring elements `i + 1` and `i` of a hidden sequence. All its elements lie in `[lower, upper]`. Return how many sequences are possible.

**Example**
```
[1,-3,4], lower = 1, upper = 6       → 2
[3,-4,5,1,-2], lower = -4, upper = 5 → 4
[4,-7,2], lower = 3, upper = 6       → 0
```

**Constraints**
* `1 <= differences.length <= 10^5`, values up to `10^5` in absolute value

## Approach: Width of the sequence

> All sequences have the same shape; only its height range matters.

**Shift the shape.** Start with 0 and compute the lowest and highest point. The shape needs `highest - lowest`; in the allowed range of width `upper - lower`, it can be shifted to `(upper - lower) - (highest - lowest) + 1` places. The sums may exceed an `int`.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2145/v2/HiddenSequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2145/v2/HiddenSequencesTest.java` | JUnit 6 tests |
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

* [v1-try-every-first-value](../v1-try-every-first-value/README.md): Try every first value (`O(n · (upper - lower))` time, `O(1)` space)
