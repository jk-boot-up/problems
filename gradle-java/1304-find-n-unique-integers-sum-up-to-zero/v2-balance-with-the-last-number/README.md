# 1304. Find N Unique Integers Sum up to Zero — v2: Balance with the last number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/)

## Problem

Return any array of `n` **distinct** integers that add up to 0.

**Example**
```
n = 5 → [-2,-1,0,1,2]   (any valid answer is accepted)
n = 1 → [0]
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Balance with the last number

> Take 1 to n - 1 and the negative of their sum.

**One number repairs everything.** The first numbers are different and positive. Their negative sum is negative, or 0 for `n = 1`, so it is different from all others.

* Time: **O(n)** — one step per number.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1304/v2/SumZero.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1304/v2/SumZeroTest.java` | JUnit 6 tests |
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

* [v1-symmetric-pairs](../v1-symmetric-pairs/README.md): Symmetric pairs (`O(n)` time, `O(1)` space)
