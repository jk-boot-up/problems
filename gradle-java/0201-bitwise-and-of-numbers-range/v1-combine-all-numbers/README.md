# 201. Bitwise AND of Numbers Range — v1: Combine all numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bitwise-and-of-numbers-range/)

## Problem

Return the bitwise AND of all integers in the inclusive range `[left, right]`.

**Example**
```
[5, 7] → 4,   [0, 0] → 0,   [1, 2147483647] → 0
```

**Constraints**
* `0 <= left <= right <= 2^31 - 1`

## Approach: Combine all numbers

> Apply the operation to each number until the result is 0.

**Direct translation.** Once the result is 0, it stays 0, so the loop can end. For ranges with a large common part, all numbers must be visited. `long` avoids an endless loop at the largest `int`.

* Time: **O(n)** — for a range with `n` numbers.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0201/v1/RangeBitwiseAnd.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0201/v1/RangeBitwiseAndTest.java` | JUnit 6 tests |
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

* [v2-common-prefix-by-shifting](../v2-common-prefix-by-shifting/README.md): Common prefix by shifting (`O(1)` time, `O(1)` space)
* [v3-remove-the-lowest-ones](../v3-remove-the-lowest-ones/README.md): Remove the lowest ones (`O(1)` time, `O(1)` space)
