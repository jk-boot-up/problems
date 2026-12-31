# 1385. Find the Distance Value Between Two Arrays — v1: Compare all pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-distance-value-between-two-arrays/)

## Problem

Return the number of elements `x` in `arr1` for which no element `y` in `arr2` satisfies `|x - y| <= d`.

**Example**
```
[4,5,8], [10,9,1,8], d = 2         → 2
[1,4,2,3], [-4,-3,6,10,20,30], d = 3 → 2
```

**Constraints**
* up to `500` elements each

## Approach: Compare all pairs

> Look for a close element in the whole second array.

**Brute force.** Stop at the first element that is close enough.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1385/v1/DistanceValue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1385/v1/DistanceValueTest.java` | JUnit 6 tests |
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

* [v2-closest-element-by-bisection](../v2-closest-element-by-bisection/README.md): Closest element by bisection (`O((n + m) log m)` time, `O(m)` space)
