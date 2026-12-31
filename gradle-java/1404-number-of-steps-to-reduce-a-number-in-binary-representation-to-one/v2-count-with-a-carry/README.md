# 1404. Number of Steps to Reduce a Number in Binary Representation to One — v2: Count with a carry

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-in-binary-representation-to-one/)

## Problem

`s` is a number in binary. If it is even, divide it by 2; if it is odd, add 1. Return the number of steps until it is 1.

**Example**
```
"1101" → 6   (13, 14, 7, 8, 4, 2, 1)
"10"   → 1
"1"    → 0
```

**Constraints**
* `1 <= s.length <= 500`

## Approach: Count with a carry

> Read the bits from the right: a bit that becomes 1 with the carry costs two steps, otherwise one.

**No big arithmetic.** Dividing removes the last bit. Adding 1 to an odd number creates a carry that stays from then on. Look at `bit + carry`: if it is 1, the number is odd: add and divide, two steps, and the carry is 1. If it is 0 or 2, only divide. At the first bit, a carry turns `1` into `10`,
which costs one more division.

* Time: **O(n)** — one pass over the bits.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1404/v2/StepsToOne.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1404/v2/StepsToOneTest.java` | JUnit 6 tests |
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

* [v1-simulate-on-the-digits](../v1-simulate-on-the-digits/README.md): Simulate on the digits (`O(n²)` time, `O(n)` space)
