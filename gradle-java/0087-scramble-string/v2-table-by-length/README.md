# 87. Scramble String — v2: Table by length

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/scramble-string/)

## Problem

A string is scrambled by splitting it into two non-empty parts, optionally swapping them, and scrambling each part recursively. Return
`true` if `s2` is a scrambled string of `s1`.

**Example**
```
"great", "rgeat" → true,   "abcde", "caebd" → false,   "a", "a" → true
```

**Constraints**
* `1 <= s1.length <= 30`; `s2.length == s1.length`

## Approach: Table by length

> Decide all pairs of parts from short to long.

**Bottom-up DP.** `ok[length][i][j]` tells whether the part of `s1` from `i` and the part of `s2` from `j` can be scrambled into each other. For each cut, compare front with front and back with back, or crosswise after a swap. All shorter lengths are already finished.

* Time: **O(n⁴)** — `n³` entries with up to `n` cuts; the chart has no class above n³.
* Space: **O(n³)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0087/v2/ScrambleString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0087/v2/ScrambleStringTest.java` | JUnit 6 tests |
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

* [v1-memoized-recursion-with-pruning](../v1-memoized-recursion-with-pruning/README.md): Memoized recursion with pruning (`O(n⁴)` time, `O(n³)` space)
