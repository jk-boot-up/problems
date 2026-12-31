# 1903. Largest Odd Number in String — v1: Test all substrings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-odd-number-in-string/)

## Problem

Return the largest odd number that is a non-empty substring of `num`, or `""` if there is none.

**Example**
```
"52"    → "5"
"4206"  → ""
"35427" → "35427"
```

**Constraints**
* `1 <= num.length <= 10^5`, no leading zeros

## Approach: Test all substrings

> Go through every substring and keep the largest odd one.

**Brute force.** Compare numbers as texts: first by length, then by digits. Substrings with a leading zero are skipped; they never win.

* Time: **O(n³)** — `n²` substrings, copied and compared.
* Space: **O(n)** — the best substring.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1903/v1/LargestOddNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1903/v1/LargestOddNumberTest.java` | JUnit 6 tests |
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

* [v2-last-odd-digit](../v2-last-odd-digit/README.md): Last odd digit (`O(n)` time, `O(1)` space)
