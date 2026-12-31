# 1297. Maximum Number of Occurrences of a Substring — v1: Count every allowed length

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-occurrences-of-a-substring/)

## Problem

Return how often the most frequent substring occurs that has at most `maxLetters` different letters and a length between `minSize` and `maxSize`. Occurrences may overlap.

**Example**
```
"aababcaab", maxLetters = 2, minSize = 3, maxSize = 4 → 2
"aaaa", maxLetters = 1, minSize = 3, maxSize = 3      → 2
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= minSize <= maxSize <= 26`

## Approach: Count every allowed length

> Go through all start positions and all lengths from minSize to maxSize.

**Literal solution.** For each start, extend to `maxSize`, stop when there are too many different letters, and count every text of allowed length.

* Time: **O(n · maxSize²)** — up to `maxSize` texts per start, each hashed.
* Space: **O(n · maxSize²)** — all counted texts.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1297/v1/MaxSubstringOccurrences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1297/v1/MaxSubstringOccurrencesTest.java` | JUnit 6 tests |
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

* [v2-only-the-smallest-size-matters](../v2-only-the-smallest-size-matters/README.md): Only the smallest size matters (`O(n · minSize)` time, `O(n · minSize)` space)
