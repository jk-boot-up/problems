# 3445. Maximum Difference Between Even and Odd Frequency II — v2: Best prefix per parity

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-difference-between-even-and-odd-frequency-ii/)

## Problem

`s` consists of the digits 0 to 4. In a substring of length at least `k`, let `a` be a character with an odd frequency and `b` one with an even frequency greater than 0. Return the largest `freq[a] - freq[b]`.

**Example**
```
"12233", k = 4   → -1
"1122211", k = 3 → 1
"110", k = 3     → -1
```

**Constraints**
* up to `3 * 10^4` characters

## Approach: Best prefix per parity

> Fix the two characters, then combine each end with the best earlier start of the right parity.

**Prefix differences.** There are only 20 pairs `(a, b)`. For a pair, let `d` be the count of `a` minus the count of `b` in a prefix. The value of a substring is `d(end) - d(start)`, so the smallest `d(start)` is best. The parity of both counts decides which starts fit: `a` must change its parity, `b` must not. Therefore keep one minimum for each of the four parity combinations. A start is released only when the substring is long enough and contains `b`; the left pointer only moves forward.

* Time: **O(20 · n)** — one pass with two pointers per pair.
* Space: **O(1)** — four minima.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3445/v2/FrequencyDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3445/v2/FrequencyDifferenceTest.java` | JUnit 6 tests |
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

* [v1-count-every-substring](../v1-count-every-substring/README.md): Count every substring (`O(5 · n²)` time, `O(1)` space)
