# 2028. Find Missing Observations — v2: Distribute evenly

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-missing-observations/)

## Problem

Of `n + m` dice rolls, only the `m` values in `rolls` are known, and the average `mean` of all of them. Return `n` possible values from 1 to 6 for the missing rolls, or an empty array if there are none.

**Example**
```
[3,2,4,3], mean = 4, n = 2 → [6,6]
[1,5,6], mean = 3, n = 4   → [2,3,2,2]
[1,2,3,4], mean = 6, n = 4 → []
```

**Constraints**
* `1 <= n, m <= 10^5`

## Approach: Distribute evenly

> The missing sum is known; divide it by n and hand out the remainder.

**Limits of the sum.** The missing rolls must add up to `mean · (n + m) - sum`. This is possible exactly if the value is between `n` and `6n`. Then every roll gets the quotient, and the first `remainder` rolls get one more.

* Time: **O(n + m)** — one pass over each part.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2028/v2/MissingRolls.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2028/v2/MissingRollsTest.java` | JUnit 6 tests |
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

* [v1-largest-value-first](../v1-largest-value-first/README.md): Largest value first (`O(n + m)` time, `O(1)` space)
