# 3314. Construct the Minimum Bitwise Array I — v2: Clear one bit

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-the-minimum-bitwise-array-i/)

## Problem

For each prime `p` in `nums`, find the smallest `x` with `x OR (x + 1) == p`, or -1 if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `1000`

## Approach: Clear one bit

> x OR (x + 1) sets the lowest zero of x, so take one bit away again, as high as possible.

**Ones at the end.** `x + 1` turns the ones at the end of `x` into zeros and the lowest zero into a one; the OR just fills this zero. So `x` is `p` with one bit removed from its block of ones at the end. Removing the highest bit of this block gives the smallest `x`. With `low = ~p & (p + 1)`, the lowest zero of `p`, this bit is `low / 2`. Only 2 has no 1 at the end.

* Time: **O(n)** — constant work per number.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3314/v2/MinimumBitwiseArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3314/v2/MinimumBitwiseArrayTest.java` | JUnit 6 tests |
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

* [v1-try-all-smaller-numbers](../v1-try-all-smaller-numbers/README.md): Try all smaller numbers (`O(n · V)` time, `O(1)` space)
