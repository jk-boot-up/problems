# 3019. Number of Changing Keys — v1: Convert to lower case

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-changing-keys/)

## Problem

A user typed the letters of `s`. Return how often the key changed; upper and lower case of the same letter use the same key.

**Example**
```
"aAbBcC"   → 2
"AaAaAaaA" → 0
```

**Constraints**
* `1 <= s.length <= 100`

## Approach: Convert to lower case

> Convert first, then compare neighbouring letters.

**Library method.** Easy to read and independent of bit patterns.

* Time: **O(n)** — conversion and one pass.
* Space: **O(n)** — the converted string.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3019/v1/ChangingKeys.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3019/v1/ChangingKeysTest.java` | JUnit 6 tests |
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

* [v2-ignore-the-case-bit](../v2-ignore-the-case-bit/README.md): Ignore the case bit (`O(n)` time, `O(1)` space)
