# 1758. Minimum Changes To Make Alternating Binary String — v1: DP over the last digit

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-changes-to-make-alternating-binary-string/)

## Problem

One operation changes a `0` to `1` or vice versa. Return the smallest number of operations so that no two neighbours are equal.

**Example**
```
"0100" → 1
"10"   → 0
"1111" → 2
```

**Constraints**
* `1 <= s.length <= 10^4`

## Approach: DP over the last digit

> Keep the cost of a valid prefix for each possible last digit.

**General method.** `zero` is the lowest cost so far if the last digit is 0, `one` if it is 1. For the next digit, 0 can only follow 1 and vice versa. This also works when the changes have different costs.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1758/v1/AlternatingBinaryString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1758/v1/AlternatingBinaryStringTest.java` | JUnit 6 tests |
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

* [v2-count-differences-to-one-pattern](../v2-count-differences-to-one-pattern/README.md): Count differences to one pattern (`O(n)` time, `O(1)` space)
