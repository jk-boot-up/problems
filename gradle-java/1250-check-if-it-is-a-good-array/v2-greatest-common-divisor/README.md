# 1250. Check If It Is a Good Array — v2: Greatest common divisor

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

## Approach: Greatest common divisor

> The sums that can be formed are exactly the multiples of the greatest common divisor.

**Bézout's identity.** With factors `x, y`, the sums `a·x + b·y` are exactly the multiples of `gcd(a, b)`; the same holds for more numbers. So 1 is possible if and only if the greatest common divisor of all numbers is 1. Stop as soon as it becomes 1.

* Time: **O(n + log V)** — the divisor only gets smaller, so all steps of the Euclidean algorithm together are few.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1250/v2/GoodArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1250/v2/GoodArrayTest.java` | JUnit 6 tests |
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

* [v1-search-a-common-divisor](../v1-search-a-common-divisor/README.md): Search a common divisor (`O(√V + n · D)` time, `O(1)` space)
