# 72. Edit Distance — v2: 2D DP table

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/edit-distance/)

## Problem

Return the minimum number of operations (insert a character, delete a character, replace a character) to convert `word1` into `word2`.

**Example**
```
horse → ros:  3  (replace h→r, delete r, delete e)
intention → execution:  5
```

**Constraints**
* `0 <= word1.length, word2.length <= 500`; lowercase letters.

## Approach: 2D DP table

> d[i][j] = edits to turn the first i letters of word1 into the first j letters of word2; each cell takes the cheapest last edit.

**Levenshtein DP.** `d[i][0] = i`, `d[0][j] = j`. If `word1[i-1] == word2[j-1]`, `d[i][j] = d[i-1][j-1]`; otherwise
`1 + min(d[i-1][j-1] (replace), d[i-1][j] (delete), d[i][j-1] (insert))`.

* Time: **O(m·n)** — every cell once.
* Space: **O(m·n)** — the table (one row would also do).

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0072/v2/EditDistance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0072/v2/EditDistanceTest.java` | JUnit 6 tests |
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

* [v1-recursion](../v1-recursion/README.md): Recursion (`O(3^(m+n))` time, `O(m + n)` space)
