# 1979. Find Greatest Common Divisor of Array — v2: Euclid with minimum and maximum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-greatest-common-divisor-of-array/)

## Problem

Return the greatest common divisor of the smallest and the largest number of the array.

**Example**
```
[2,5,6,9,10] → 2
[7,5,6,8,3]  → 1
[3,3]        → 3
```

**Constraints**
* up to `1000` numbers up to `1000`

## Approach: Euclid with minimum and maximum

> Find the smallest and the largest number, then compute their greatest common divisor.

**Euclid's algorithm.** `gcd(a, b) = gcd(b, a mod b)`, until the second number is 0. All other numbers of the array do not matter.

* Time: **O(n + log V)** — one pass, then a few divisions.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1979/v2/GcdOfArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1979/v2/GcdOfArrayTest.java` | JUnit 6 tests |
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

* [v1-count-down](../v1-count-down/README.md): Count down (`O(n + V)` time, `O(1)` space)
