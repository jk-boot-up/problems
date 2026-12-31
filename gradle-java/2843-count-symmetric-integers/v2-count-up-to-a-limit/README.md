# 2843. Count Symmetric Integers — v2: Count up to a limit

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-symmetric-integers/)

## Problem

A number with `2n` digits is symmetric if the sum of its first `n` digits equals the sum of its last `n` digits. Return how many symmetric numbers lie in `[low, high]`.

**Example**
```
1 to 100     → 9   (11, 22, …, 99)
1200 to 1230 → 4   (1203, 1212, 1221, 1230)
```

**Constraints**
* `1 <= low <= high <= 10^4`

## Approach: Count up to a limit

> Count all symmetric numbers up to a limit by their left half, and subtract two such counts.

**Difference of two counts.** With two digits, the symmetric numbers are the multiples of 11. With four digits, take the left half: for its digit sum `s`, there are `s + 1` fitting right halves if `s <= 9`, otherwise `19 - s`. Only for the last left half, the right halves must be tested one by one.

* Time: **O(√V)** — `V` is `high`; at most 90 left halves and 100 right halves.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2843/v2/SymmetricIntegers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2843/v2/SymmetricIntegersTest.java` | JUnit 6 tests |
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

* [v1-test-every-number](../v1-test-every-number/README.md): Test every number (`O(V)` time, `O(1)` space)
