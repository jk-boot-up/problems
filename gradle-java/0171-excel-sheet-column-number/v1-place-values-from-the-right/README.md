# 171. Excel Sheet Column Number — v1: Place values from the right

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/excel-sheet-column-number/)

## Problem

Given a column title as shown in a spreadsheet, return its column number (`A → 1`, `Z → 26`, `AA → 27`, …).

**Example**
```
"A"  → 1
"AB" → 28
"ZY" → 701
```

**Constraints**
* `1 <= columnTitle.length <= 7`, upper-case letters, value at most `2^31 - 1`

## Approach: Place values from the right

> Multiply each letter by its power of 26 and add everything.

**Like in the decimal system.** The last letter counts 1, the one before 26, then 26² and so on. The power is kept in a separate variable, which must be a `long`, since it is multiplied once more after the last letter.

* Time: **O(n)** — one step per letter.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0171/v1/ExcelColumnNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0171/v1/ExcelColumnNumberTest.java` | JUnit 6 tests |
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

* [v2-horner-s-rule-in-base-26](../v2-horner-s-rule-in-base-26/README.md): Horner's rule in base 26 (`O(n)` time, `O(1)` space)
