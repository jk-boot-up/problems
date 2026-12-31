# 1392. Longest Happy Prefix — v3: Prefix function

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

## Approach: Prefix function

> The last value of the KMP prefix function is exactly the length that is asked for.

**Extend or fall back.** `border[i]` is the length of the longest prefix that also ends at index `i`. If the next letter continues the current border, it grows by one. Otherwise, try the next shorter one, which is the border of the border.

* Time: **O(n)** — every fall back is paid for by an earlier extension.
* Space: **O(n)** — the border lengths.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1392/v3/HappyPrefix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1392/v3/HappyPrefixTest.java` | JUnit 6 tests |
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
* [v2-rolling-hash](../v2-rolling-hash/README.md): Rolling hash (`O(n)` time, `O(1)` space)
