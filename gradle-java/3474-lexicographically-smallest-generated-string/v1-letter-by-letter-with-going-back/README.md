# 3474. Lexicographically Smallest Generated String — v1: Letter by letter with going back

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lexicographically-smallest-generated-string/)

## Problem

`str1` has length `n`, `str2` length `m`. A word of length `n + m - 1` is generated if, for every index `i`: with `str1[i] = 'T'`, the part of length `m` from `i` equals `str2`; with `'F'`, it does not. Return the lexicographically smallest generated word, or `""`.

**Example**
```
"TFTF", "ab"  → "ababa"
"TFTF", "abc" → ""
"F", "d"      → "a"
```

**Constraints**
* `1 <= n <= 10^4`, `1 <= m <= 500`

## Approach: Letter by letter with going back

> Try a first at each place and check every part as soon as it is complete.

**Backtracking.** Letters after `b` are only necessary where `str2` is forced. So at each place, try `a`, `b` and the forced letter, in order. When a part of length `m` is complete, it must fit to its `T` or `F`. The first complete word is the smallest one.

* Time: **O(3^(n+m))** — in the worst case.
* Space: **O(n + m)** — the word and the recursion.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3474/v1/GeneratedString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3474/v1/GeneratedStringTest.java` | JUnit 6 tests |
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

* [v2-fill-then-repair](../v2-fill-then-repair/README.md): Fill, then repair (`O(n · m)` time, `O(n + m)` space)
