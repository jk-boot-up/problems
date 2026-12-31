# 12. Integer to Roman — v1: One table per decimal place

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array / String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/integer-to-roman/)

## Problem

Convert an integer `num` (1 to 3999) to a Roman numeral. Use the standard symbols `I, V, X, L, C, D, M` and the
subtractive forms `IV, IX, XL, XC, CD, CM`. `I`, `X`, `C` and `M` may repeat up to three times in a row; `V`, `L` and `D` never repeat.

**Example 1**
```
Input:  num = 3749
Output: "MMMDCCXLIX"
```

**Example 2**
```
Input:  num = 58
Output: "LVIII"
```

**Constraints**
* `1 <= num <= 3999`

## Approach: One table per decimal place

> Look up the symbols for thousands, hundreds, tens and ones.

**Digits are independent.** Each decimal digit is written on its own, always after the same pattern. Four small tables hold all results, so the special cases such as 4 and 9 need no logic.

* Time: **O(1)** — four lookups.
* Space: **O(1)** — 34 short texts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0012/v1/IntegerToRoman.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0012/v1/IntegerToRomanTest.java` | JUnit 6 tests |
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

* [v2-greedy-value-table](../v2-greedy-value-table/README.md): Greedy value table (`O(1)` time, `O(1)` space)
