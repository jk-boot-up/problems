# 1044. Longest Duplicate Substring — v2: Binary search with a rolling hash

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-duplicate-substring/)

## Problem

Return the longest substring that occurs at least twice in `s` (the occurrences may overlap), or `""`.

**Example**
```
"banana" → "ana"
"abcd"   → ""
```

**Constraints**
* `2 <= s.length <= 3 * 10^4`

## Approach: Binary search with a rolling hash

> If a length occurs twice, all shorter ones do too; test each length with a rolling hash.

**Search the length.** For a length, slide a window over `s` and update a hash value: remove the first letter, append the next. Equal hashes may be a chance hit, so compare the texts with all earlier starts of this hash. A 61-bit prime makes chance hits practically impossible.

* Time: **O(n log n)** — on average; one linear pass per tested length, with one text comparison for the hit.
* Space: **O(n)** — the hash values of a pass.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1044/v2/LongestDuplicateSubstring.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1044/v2/LongestDuplicateSubstringTest.java` | JUnit 6 tests |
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

* [v1-compare-all-pairs-of-starts](../v1-compare-all-pairs-of-starts/README.md): Compare all pairs of starts (`O(n²)` time, `O(n)` space)
