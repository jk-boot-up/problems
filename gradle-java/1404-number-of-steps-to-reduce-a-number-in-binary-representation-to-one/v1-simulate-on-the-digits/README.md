# 1404. Number of Steps to Reduce a Number in Binary Representation to One — v1: Simulate on the digits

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

## Approach: Simulate on the digits

> Apply both rules directly to the binary string.

**Do what the task says.** An even number loses its last character. For an odd one, add 1 with the usual carry through the trailing ones.

* Time: **O(n²)** — each addition may touch all digits.
* Space: **O(n)** — the changing number.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1404/v1/StepsToOne.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1404/v1/StepsToOneTest.java` | JUnit 6 tests |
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

* [v2-count-with-a-carry](../v2-count-with-a-carry/README.md): Count with a carry (`O(n)` time, `O(1)` space)
