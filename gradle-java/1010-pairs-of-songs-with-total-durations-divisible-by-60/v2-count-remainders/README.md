# 1010. Pairs of Songs With Total Durations Divisible by 60 — v2: Count remainders

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/)

## Problem

Return the number of pairs `i < j` for which `time[i] + time[j]` is divisible by 60.

**Example**
```
[30,20,150,100,40] → 3
[60,60,60]         → 3
```

**Constraints**
* `1 <= time.length <= 6 * 10^4`, `1 <= time[i] <= 500`

## Approach: Count remainders

> Two durations fit if their remainders modulo 60 add up to 0 or 60.

**Partner remainder.** A song with remainder `r` needs an earlier song with remainder `(60 - r) % 60`. Keep a counter per remainder of the songs seen so far; add the partner count, then count the song itself.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 60 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1010/v2/PairsDivisibleBy60.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1010/v2/PairsDivisibleBy60Test.java` | JUnit 6 tests |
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

* [v1-check-all-pairs](../v1-check-all-pairs/README.md): Check all pairs (`O(n²)` time, `O(1)` space)
