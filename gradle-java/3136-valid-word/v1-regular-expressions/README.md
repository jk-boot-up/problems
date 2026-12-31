# 3136. Valid Word — v1: Regular expressions

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-word/)

## Problem

A word is valid if it has at least 3 characters, contains only letters and digits, and has at least one vowel and at least one consonant (upper or lower case).

**Example**
```
"234Adas" → true
"b3"      → false
"a3$e"    → false
```

**Constraints**
* `1 <= word.length <= 20`, letters, digits, `@`, `#`, `$`

## Approach: Regular expressions

> Express every rule as a pattern.

**One pattern per rule.** The word must match `[a-zA-Z0-9]{3,}`, contain a vowel, and contain a letter that is no vowel.

* Time: **O(n)** — the patterns are matched in a few linear passes.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3136/v1/ValidWord.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3136/v1/ValidWordTest.java` | JUnit 6 tests |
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

* [v2-one-pass-with-flags](../v2-one-pass-with-flags/README.md): One pass with flags (`O(n)` time, `O(1)` space)
