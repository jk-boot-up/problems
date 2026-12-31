# 605. Can Place Flowers — v1: Count the gaps

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/can-place-flowers/)

## Problem

A flowerbed is an array of `0` (empty) and `1` (planted); flowers may not be adjacent. Return `true` if `n` new flowers can be planted.

**Example**
```
flowerbed = [1,0,0,0,1], n = 1 → true
flowerbed = [1,0,0,0,1], n = 2 → false
```

**Constraints**
* `1 <= flowerbed.length <= 2 * 10^4`

## Approach: Count the gaps

> A gap of empty places has room for a number that follows directly from its length.

**Formula per gap.** Between two flowers, a gap of `z` empty places has room for `(z - 1) / 2` new flowers. At the edges, there is no neighbour outside: imagine one more empty place there, so that `z` grows by 1. Starting with `z = 1` and adding 1 at the end covers both edges.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0605/v1/CanPlaceFlowers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0605/v1/CanPlaceFlowersTest.java` | JUnit 6 tests |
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

* [v2-greedy-left-to-right](../v2-greedy-left-to-right/README.md): Greedy left to right (`O(n)` time, `O(1)` space)
