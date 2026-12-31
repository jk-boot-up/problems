# 2680. Maximum OR — v1: Prefix and suffix OR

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

## Approach: Prefix and suffix OR

> Combine everything before and everything behind each number.

**Two directions.** OR has no inverse operation, so the OR of all others is composed of a prefix and a suffix.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the suffix values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2680/v1/MaximumOr.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2680/v1/MaximumOrTest.java` | JUnit 6 tests |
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

* [v2-bits-that-occur-more-than-once](../v2-bits-that-occur-more-than-once/README.md): Bits that occur more than once (`O(n)` time, `O(1)` space)
