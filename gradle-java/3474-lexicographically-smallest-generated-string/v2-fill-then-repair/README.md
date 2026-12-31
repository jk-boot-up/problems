# 3474. Lexicographically Smallest Generated String — v2: Fill, then repair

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

## Approach: Fill, then repair

> Write all forced letters, fill the rest with a, and change one letter where a forbidden match remains.

**Three steps.** First write `str2` at every `T`; a contradiction means no solution. All other places are free and get `a`. Then test every `F` from left to right: if its part equals `str2`, one free letter must become `b`. The last free place in the part changes the word the least. If there is no free place, there is no solution.

* Time: **O(n · m)** — each part is compared once.
* Space: **O(n + m)** — the word and the marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3474/v2/GeneratedString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3474/v2/GeneratedStringTest.java` | JUnit 6 tests |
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

* [v1-letter-by-letter-with-going-back](../v1-letter-by-letter-with-going-back/README.md): Letter by letter with going back (`O(3^(n+m))` time, `O(n + m)` space)
