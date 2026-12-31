# 2680. Maximum OR — v2: Bits that occur more than once

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-or/)

## Problem

In one operation, multiply a number by 2. Return the largest possible OR of all numbers after at most `k` operations.

**Example**
```
[12,9], k = 1  → 30
[8,1,2], k = 2 → 35
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= nums[i] <= 10^9`, `1 <= k <= 15`

## Approach: Bits that occur more than once

> Two masks are enough to know the OR of all other numbers.

**All operations on one number.** The highest bit of the result decides, and it gets highest if one number takes all shifts. Try each number. The OR of the others consists of the bits that occur at least twice (`twice`) and the bits of the total OR that are not in this number.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two masks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2680/v2/MaximumOr.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2680/v2/MaximumOrTest.java` | JUnit 6 tests |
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

* [v1-prefix-and-suffix-or](../v1-prefix-and-suffix-or/README.md): Prefix and suffix OR (`O(n)` time, `O(n)` space)
