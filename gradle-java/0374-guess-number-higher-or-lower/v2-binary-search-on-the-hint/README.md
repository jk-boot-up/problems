# 374. Guess Number Higher or Lower — v2: Binary search on the hint

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/guess-number-higher-or-lower/)

## Problem

A number `pick` is chosen from `1..n`. The API `guess(num)` returns `-1` if `num > pick`, `1` if `num < pick`, `0` if correct. Return `pick`.
(Here the API is a method of the same class, initialised with the hidden pick.)

**Example**
```
n = 10, pick = 6 → 6,   n = 1, pick = 1 → 1
```

**Constraints**
* `1 <= pick <= n <= 2^31 - 1`

## Approach: Binary search on the hint

> Binary search guided by the hint: too high, too low, or correct.

**Binary search.** Halve `[lo, hi]` according to `guess(mid)`, using `>>>` so `lo + hi` never overflows.

* Time: **O(log n)** — about 31 guesses at most.
* Space: **O(1)** — two bounds.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0374/v2/GuessNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0374/v2/GuessNumberTest.java` | JUnit 6 tests |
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

* [v1-two-guesses-per-round](../v1-two-guesses-per-round/README.md): Two guesses per round (`O(log n)` time, `O(1)` space)
