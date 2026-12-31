# 3487. Maximum Unique Subarray Sum After Deletion — v2: Sum of different positive numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-unique-subarray-sum-after-deletion/)

## Problem

Delete any numbers of the array, but not all. Then choose a subarray in which all values are different. Return its largest possible sum.

**Example**
```
[1,2,3,4,5]         → 15
[1,1,0,1,1]         → 1
[1,2,-1,-2,1,0,-1]  → 3
```

**Constraints**
* up to `100` numbers from `-100` to `100`

## Approach: Sum of different positive numbers

> Deletions remove everything disturbing, so take each positive value once.

**Free choice.** Because of the deletions, any subset can become the subarray. Every different positive value helps once; zeros and negative numbers never do. If there is no positive value, one number must still be chosen: the largest.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 101 marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3487/v2/UniqueSubarraySum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3487/v2/UniqueSubarraySumTest.java` | JUnit 6 tests |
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

* [v1-sort-and-go-down](../v1-sort-and-go-down/README.md): Sort and go down (`O(n log n)` time, `O(n)` space)
