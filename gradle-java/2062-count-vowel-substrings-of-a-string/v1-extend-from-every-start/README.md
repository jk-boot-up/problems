# 2062. Count Vowel Substrings of a String — v1: Extend from every start

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-vowel-substrings-of-a-string/)

## Problem

Count the substrings of `word` that consist only of vowels and contain all five vowels.

**Example**
```
"aeiouu"        → 2
"unicornarihan" → 0
"cuaieuouac"    → 7
```

**Constraints**
* `1 <= word.length <= 100`

## Approach: Extend from every start

> From each start, move right while the letters are vowels and count once all five are present.

**Brute force.** A five-bit mask records the vowels seen since the start. Every end with a full mask counts.

* Time: **O(n²)** — every start and end.
* Space: **O(1)** — the mask.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2062/v1/CountVowelSubstrings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2062/v1/CountVowelSubstringsTest.java` | JUnit 6 tests |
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

* [v2-last-position-of-each-vowel](../v2-last-position-of-each-vowel/README.md): Last position of each vowel (`O(n)` time, `O(1)` space)
