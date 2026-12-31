# 1611. Minimum One Bit Operations to Make Integers Zero — v1: Recursion over the highest bit

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-one-bit-operations-to-make-integers-zero/)

## Problem

Two operations are allowed on the binary form of `n`: flip bit 0; or flip bit `i` if bit `i - 1` is 1 and all bits below it are 0. Return the fewest operations to reach 0.

**Example**
```
3 → 2   (11 → 01 → 00)
6 → 4   (110 → 010 → 011 → 001 → 000)
```

**Constraints**
* `0 <= n <= 10^9`

## Approach: Recursion over the highest bit

> A lone bit k needs 2^(k+1) - 1 steps; the other bits save theirs.

**Going the same way.** From `2^k` to 0 it takes `2^(k+1) - 1` operations: first produce a 1 at `k - 1`, flip bit `k`, then remove the lower one. On the way, the lower part passes through all its states, including the lower part of `n`. The steps to that point are already done: `f(n) = 2^(k+1) - 1 - f(n without bit k)`.

* Time: **O(log n)** — one call per 1 bit.
* Space: **O(log n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1611/v1/OneBitOperations.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1611/v1/OneBitOperationsTest.java` | JUnit 6 tests |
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

* [v2-position-in-the-gray-code](../v2-position-in-the-gray-code/README.md): Position in the Gray code (`O(log n)` time, `O(1)` space)
