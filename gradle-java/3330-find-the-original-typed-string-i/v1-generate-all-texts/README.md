# 3330. Find the Original Typed String I — v1: Generate all texts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-original-typed-string-i/)

## Problem

While typing, at most one key was pressed too long, so that its character appears more often than intended. Return how many different texts may have been intended when `word` appeared.

**Example**
```
"abbcccc" → 5
"abcd"    → 1
"aaaa"    → 4
```

**Constraints**
* `1 <= word.length <= 100`

## Approach: Generate all texts

> Shorten each group in all ways and collect the results in a set.

**Explicit list.** Deleting the first 1, 2, … characters of a group produces all candidates. The set shows that they are all different.

* Time: **O(n²)** — up to `n` texts of length `n`.
* Space: **O(n²)** — the texts.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3330/v1/PossibleOriginals.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3330/v1/PossibleOriginalsTest.java` | JUnit 6 tests |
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

* [v2-count-equal-neighbours](../v2-count-equal-neighbours/README.md): Count equal neighbours (`O(n)` time, `O(1)` space)
