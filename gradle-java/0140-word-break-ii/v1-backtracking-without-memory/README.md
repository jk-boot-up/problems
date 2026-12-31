# 140. Word Break II — v1: Backtracking without memory

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-break-ii/)

## Problem

Return every way to split `s` into a space-separated sentence of dictionary words (words may be reused), in any order.

**Example**
```
s = "catsanddog", wordDict = ["cat","cats","and","sand","dog"] → ["cats and dog","cat sand dog"]
s = "catsandog", same dict → []
```

**Constraints**
* `1 <= s.length <= 20`

## Approach: Backtracking without memory

> Choose a fitting word, continue with the rest, and take it back.

**Direct search.** At each position, try all prefixes that are in the dictionary. A sentence is complete at the end of the text. Rests that cannot be split are examined again for each way that leads to them.

* Time: **O(2ⁿ · n)** — up to two choices at every gap.
* Space: **O(n + W)** — recursion depth and the dictionary with `W` letters.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0140/v1/WordBreakII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0140/v1/WordBreakIITest.java` | JUnit 6 tests |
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

* [v2-memoized-backtracking](../v2-memoized-backtracking/README.md): Memoized backtracking (`O(2ⁿ)` time, `O(2ⁿ)` space)
