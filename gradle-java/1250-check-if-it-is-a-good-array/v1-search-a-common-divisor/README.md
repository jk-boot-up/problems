# 1250. Check If It Is a Good Array — v1: Search a common divisor

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-it-is-a-good-array/)

## Problem

Multiply some of the numbers by any integers (also negative ones) and add them. Return whether the sum 1 is possible.

**Example**
```
[12,5,7,23] → true   (5 · 3 + 7 · (−2))
[29,6,10]   → true
[3,6]       → false
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`

## Approach: Search a common divisor

> If some number above 1 divides everything, the sum 1 is impossible.

**Divisors of one number.** A common divisor must also divide the first number. Go through all its divisors `d > 1` in pairs `d` and `nums[0] / d` and test each one on the whole array. If one divides all numbers, every sum is a multiple of it. If none does, the greatest common divisor is 1.

* Time: **O(√V + n · D)** — `V` is the first number and `D` the number of its divisors.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1250/v1/GoodArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1250/v1/GoodArrayTest.java` | JUnit 6 tests |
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

* [v2-greatest-common-divisor](../v2-greatest-common-divisor/README.md): Greatest common divisor (`O(n + log V)` time, `O(1)` space)
