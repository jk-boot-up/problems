# 2411. Smallest Subarrays With Maximum Bitwise OR — v1: Extend until nothing is missing

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-subarrays-with-maximum-bitwise-or/)

## Problem

For each start `i`, return the length of the shortest subarray beginning at `i` that has the largest possible OR of all subarrays from `i`.

**Example**
```
[1,0,2,1,3] → [3,3,2,2,1]
[1,2]       → [2,1]
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Approach: Extend until nothing is missing

> Compute the largest OR of each suffix and extend from every start until it is reached.

**Brute force.** The largest OR from `i` on is the OR of the whole suffix.

* Time: **O(n²)** — if the last number has a bit that no other one has.
* Space: **O(n)** — the ORs of the suffixes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2411/v1/SmallestOrSubarrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2411/v1/SmallestOrSubarraysTest.java` | JUnit 6 tests |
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

* [v2-next-place-of-every-bit](../v2-next-place-of-every-bit/README.md): Next place of every bit (`O(30 · n)` time, `O(1)` space)
