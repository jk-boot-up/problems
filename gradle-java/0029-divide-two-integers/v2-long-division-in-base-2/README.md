# 29. Divide Two Integers — v2: Long division in base 2

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-two-integers/)

## Problem

Divide two integers **without** using multiplication, division or mod. The quotient truncates toward zero. If the result overflows 32 bits,
return `2^31 - 1`.

**Example**
```
10 / 3 = 3,   7 / -3 = -2,   -2147483648 / -1 = 2147483647
```

**Constraints**
* `-2^31 <= dividend, divisor <= 2^31 - 1`; `divisor != 0`

## Approach: Long division in base 2

> Decide each binary digit of the quotient from the highest to the lowest.

**Shift and subtract.** If the shifted divisor `divisor · 2ⁱ` fits into the rest, bit `i` of the quotient is 1 and the amount is subtracted. This always takes 32 steps. Here, `long` is used for simplicity; the original problem allows only 32-bit numbers, where one would calculate with negative values.

* Time: **O(log n)** — 32 steps for 32-bit numbers.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0029/v2/DivideTwoIntegers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0029/v2/DivideTwoIntegersTest.java` | JUnit 6 tests |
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

* [v1-exponential-subtraction](../v1-exponential-subtraction/README.md): Exponential subtraction (`O(log² n)` time, `O(1)` space)
