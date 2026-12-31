# 1392. Longest Happy Prefix — v2: Rolling hash

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-happy-prefix/)

## Problem

A happy prefix is a non-empty prefix of `s` that is also a suffix, but not the whole string. Return the longest one, or `""`.

**Example**
```
"level"  → "l"
"ababab" → "abab"
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Rolling hash

> Grow the hashes of prefix and suffix by one letter at a time.

**Two hashes.** The prefix gets its new letter at the end: multiply, then add. The suffix gets it in front: add the letter times a power. Equal hashes mark a candidate; it is confirmed by a real comparison.

* Time: **O(n)** — expected; each step is constant and false candidates are very rare. Strings with many borders need further comparisons.
* Space: **O(1)** — two hashes and one power.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1392/v2/HappyPrefix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1392/v2/HappyPrefixTest.java` | JUnit 6 tests |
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

* [v1-compare-every-length](../v1-compare-every-length/README.md): Compare every length (`O(n²)` time, `O(1)` space)
* [v3-prefix-function](../v3-prefix-function/README.md): Prefix function (`O(n)` time, `O(n)` space)
