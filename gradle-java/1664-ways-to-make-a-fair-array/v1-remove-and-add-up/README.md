# 1664. Ways to Make a Fair Array — v1: Remove and add up

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/ways-to-make-a-fair-array/)

## Problem

Return the number of indices whose removal leaves an array in which the sum at even indices equals the sum at odd indices.

**Example**
```
[2,1,6,4] → 1   (remove index 1: 2 + 4 = 6)
[1,1,1]   → 3
[1,2,3]   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Remove and add up

> Compute both sums from scratch for every removal.

**Brute force.** Elements after the removed one move by one place, so their parity flips.

* Time: **O(n²)** — a full pass per index.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1664/v1/WaysToMakeFair.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1664/v1/WaysToMakeFairTest.java` | JUnit 6 tests |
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

* [v2-sides-swap-after-the-removal](../v2-sides-swap-after-the-removal/README.md): Sides swap after the removal (`O(n)` time, `O(1)` space)
