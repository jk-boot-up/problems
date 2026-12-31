# 1291. Sequential Digits — v2: Queue of growing numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sequential-digits/)

## Problem

A number has **sequential digits** if each digit is one more than the previous (like `1234`). Return all such numbers in `[low, high]`,
sorted.

**Example**
```
low = 100,  high = 300   → [123,234]
low = 1000, high = 13000 → [1234,2345,3456,4567,5678,6789,12345]
```

**Constraints**
* `10 <= low <= high <= 10^9`

## Approach: Queue of growing numbers

> Append the next digit to each number, from short to long.

**Breadth-first.** Begin with 1 to 9. Each number whose last digit is below 9 creates one longer number. The queue delivers all numbers in increasing order, without sorting.

* Time: **O(1)** — there are only 45 numbers with one to nine digits.
* Space: **O(1)** — at most nine numbers wait.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1291/v2/SequentialDigits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1291/v2/SequentialDigitsTest.java` | JUnit 6 tests |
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

* [v1-enumerate-by-length-and-start](../v1-enumerate-by-length-and-start/README.md): Enumerate by length and start (`O(1)` time, `O(1)` space)
