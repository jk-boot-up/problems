# 761. Special Binary String — v1: Explore all swaps

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Recursion &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/special-binary-string/)

## Problem

A binary string is **special** if it has as many 0s as 1s and every prefix has at least as many 1s as 0s. In one move you may swap two neighbouring non-empty special substrings. Return the largest string
(alphabetically) you can reach.

**Example**
```
"11011000" → "11100100"
"10"       → "10"
```

**Constraints**
* `1 <= s.length <= 50`, `s` is special

## Approach: Explore all swaps

> Search every string that can be reached by swaps and keep the largest.

**State search.** Starting from `s`, swap every pair of neighbouring special substrings, collect new strings in a set and continue from them. The largest string found is the answer.

* Time: **O(C(n) · n⁴)** — `C(n)` reachable strings, which grows like 2^n, with all pairs of neighbouring substrings tried in each.
* Space: **O(C(n) · n)** — the set of strings, also growing like 2^n.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0761/v1/SpecialBinaryString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0761/v1/SpecialBinaryStringTest.java` | JUnit 6 tests |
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

* [v2-recursively-sort-the-blocks](../v2-recursively-sort-the-blocks/README.md): Recursively sort the blocks (`O(n²)` time, `O(n²)` space)
