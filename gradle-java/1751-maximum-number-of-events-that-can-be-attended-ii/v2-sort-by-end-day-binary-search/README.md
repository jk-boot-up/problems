# 1751. Maximum Number of Events That Can Be Attended II — v2: Sort by end day, binary search

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended-ii/)

## Problem

`events[i] = [start, end, value]`, with both days included. Attend at most `k` events, completely and without overlap (not even on a single day). Return the largest total value.

**Example**
```
[[1,2,4],[3,4,3],[2,3,1]], k = 2        → 7
[[1,2,4],[3,4,3],[2,3,10]], k = 2       → 10
[[1,1,1],[2,2,2],[3,3,3],[4,4,4]], k = 3 → 9
```

**Constraints**
* `k * events.length <= 10^6`

## Approach: Sort by end day, binary search

> For each event, choose between skipping it and adding it to the best plan that ends before it starts.

**Rows by number of events.** Sort by end day. `best[i]` for `j` events over the first `i` events is the maximum of `best[i - 1]` and `value + row(j - 1)[p]`, where `p` is the number of events that end before this one starts. Find each `p` once by binary search.

* Time: **O(n log n + n · k)** — sorting and searching, then the table.
* Space: **O(n)** — two rows and `p`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1751/v2/EventsByValue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1751/v2/EventsByValueTest.java` | JUnit 6 tests |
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

* [v1-take-or-skip-without-memory](../v1-take-or-skip-without-memory/README.md): Take or skip without memory (`O(2^n)` time, `O(n)` space)
