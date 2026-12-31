# 3356. Zero Array Transformation II — v2: Use queries only on demand

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/zero-array-transformation-ii/)

## Problem

Query `[l, r, v]` allows each number in `l … r` to be reduced by at most `v`, chosen separately per index. Return the smallest `k` for which the first `k` queries can make all numbers 0, or `-1`.

**Example**
```
[2,0,2], [[0,2,1],[0,2,1],[1,1,3]] → 2
[4,3,2,1], [[1,3,2],[0,2,1]]       → -1
```

**Constraints**
* up to `10^5` numbers and queries

## Approach: Use queries only on demand

> Go through the array once and take the next query only if the current number is not covered yet.

**Sweep with a difference array.** `active` is the total reduction at the current index. If it is less than the number, add the next query: ranges that ended before are ignored, ranges that already began count at once, and all others are noted in the difference array. The number of used queries only grows, and each one was really necessary.

* Time: **O(n + q)** — each index and query once.
* Space: **O(n)** — the difference array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3356/v2/ZeroArrayTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3356/v2/ZeroArrayTwoTest.java` | JUnit 6 tests |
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

* [v1-binary-search-over-k](../v1-binary-search-over-k/README.md): Binary search over k (`O((n + q) log q)` time, `O(n)` space)
