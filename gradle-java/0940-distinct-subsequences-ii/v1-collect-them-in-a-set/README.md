# 940. Distinct Subsequences II — v1: Collect them in a set

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distinct-subsequences-ii/)

## Problem

Return the number of different non-empty subsequences of `s`, modulo `10^9 + 7`.

**Example**
```
"abc" → 7
"aba" → 6   (a, b, ab, ba, aa, aba)
"aaa" → 3
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters

## Approach: Collect them in a set

> Build all subsequences and let a set remove the duplicates.

**Brute force.** For each letter, take a copy of the set and append the letter to every string. The empty string is removed at the end.

* Time: **O(n · 2^n)** — up to `2^n` strings.
* Space: **O(n · 2^n)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0940/v1/DistinctSubsequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0940/v1/DistinctSubsequencesTest.java` | JUnit 6 tests |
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

* [v2-count-by-last-letter](../v2-count-by-last-letter/README.md): Count by last letter (`O(n)` time, `O(1)` space)
