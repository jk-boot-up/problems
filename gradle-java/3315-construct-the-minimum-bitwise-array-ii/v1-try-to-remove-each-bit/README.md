# 3315. Construct the Minimum Bitwise Array II — v1: Try to remove each bit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-the-minimum-bitwise-array-ii/)

## Problem

For each prime number `x` in `nums`, find the smallest `a` with `a OR (a + 1) = x`, or `-1` if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `10^9`

## Approach: Try to remove each bit

> Turn off one bit after the other and test the condition.

**Search with a test.** `a` differs from `x` in only one bit, so 30 candidates are enough. Begin with the highest bit: the first success is the smallest answer.

* Time: **O(30 · n)** — up to 30 tests per number.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3315/v1/MinimumBitwiseArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3315/v1/MinimumBitwiseArrayTest.java` | JUnit 6 tests |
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

* [v2-remove-one-of-the-last-ones](../v2-remove-one-of-the-last-ones/README.md): Remove one of the last ones (`O(n)` time, `O(1)` space)
