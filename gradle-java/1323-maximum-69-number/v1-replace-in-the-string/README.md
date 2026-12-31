# 1323. Maximum 69 Number — v1: Replace in the string

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-69-number/)

## Problem

`num` consists of the digits 6 and 9. Change at most one digit (6 to 9 or 9 to 6) to get the largest number.

**Example**
```
9669 → 9969
9996 → 9999
9999 → 9999
```

**Constraints**
* `1 <= num <= 10^4`

## Approach: Replace in the string

> Convert to text and replace the first 6.

**Library call.** `replaceFirst` changes only the leftmost 6.

* Time: **O(log n)** — the number of digits.
* Space: **O(log n)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1323/v1/Maximum69Number.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1323/v1/Maximum69NumberTest.java` | JUnit 6 tests |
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

* [v2-raise-the-first-6](../v2-raise-the-first-6/README.md): Raise the first 6 (`O(log n)` time, `O(1)` space)
