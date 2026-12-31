# 2559. Count Vowel Strings in Ranges — v2: Prefix counts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-vowel-strings-in-ranges/)

## Problem

For each query `[l, r]`, return how many of `words[l..r]` start and end with a vowel.

**Example**
```
["aba","bcb","ece","aa","e"], [[0,2],[1,4],[1,1]] → [2,3,0]
["a","e","i"], [[0,2],[0,1],[2,2]]                → [3,2,1]
```

**Constraints**
* up to `10^5` words and queries

## Approach: Prefix counts

> Count good words up to each index once; every query is then one subtraction.

**Prefix sums.** `count[i]` is the number of good words among the first `i`. The answer to `[l, r]` is `count[r + 1] - count[l]`.

* Time: **O(n + q)** — one pass over the words, O(1) per query.
* Space: **O(n)** — the prefix counts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2559/v2/VowelStringsInRanges.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2559/v2/VowelStringsInRangesTest.java` | JUnit 6 tests |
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

* [v1-count-for-every-query](../v1-count-for-every-query/README.md): Count for every query (`O(q · n)` time, `O(1)` space)
