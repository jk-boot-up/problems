# 338. Counting Bits — v1: Count each number alone

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/counting-bits/)

## Problem

For every `i` in `0..n`, return the number of `1` bits in its binary representation.

**Example**
```
n = 5 → [0,1,1,2,1,2]
```

**Constraints**
* `0 <= n <= 10^5`

**Follow-up:** O(n) without a built-in bit count.

## Approach: Count each number alone

> Delete the lowest set bit until nothing is left.

**Kernighan's trick.** `x & (x - 1)` removes the lowest one, so the loop runs once per set bit. Results of smaller numbers are not used.

* Time: **O(n log n)** — up to `log n` ones per number.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0338/v1/CountingBits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0338/v1/CountingBitsTest.java` | JUnit 6 tests |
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

* [v2-dp-on-i-1](../v2-dp-on-i-1/README.md): DP on i >> 1 (`O(n)` time, `O(1)` space)
