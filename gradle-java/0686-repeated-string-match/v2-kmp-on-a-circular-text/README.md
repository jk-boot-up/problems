# 686. Repeated String Match — v2: KMP on a circular text

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/repeated-string-match/)

## Problem

Return how often `a` must be repeated so that `b` is a substring of the result, or -1.

**Example**
```
a = "abcd", b = "cdabcdab" → 3
a = "a", b = "aa"          → 2
```

**Constraints**
* up to `10^4` letters each

## Approach: KMP on a circular text

> Read a in a circle and search b; the match must begin within the first copy.

**No repeated string needed.** The character at position `i` is `a[i mod n]`. The border table of KMP avoids going back in the text. A match that begins at `n` or later would also begin earlier by `n`, so stop when the current start reaches `n`. If the match ends at index `i`, `i / n + 1` copies are used.

* Time: **O(n + m)** — table and search.
* Space: **O(m)** — the border table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0686/v2/RepeatedStringMatch.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0686/v2/RepeatedStringMatchTest.java` | JUnit 6 tests |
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

* [v1-repeat-and-search](../v1-repeat-and-search/README.md): Repeat and search (`O((n + m) · m)` time, `O(n + m)` space)
