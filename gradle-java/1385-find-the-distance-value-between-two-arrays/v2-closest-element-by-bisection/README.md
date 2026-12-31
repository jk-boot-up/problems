# 1385. Find the Distance Value Between Two Arrays — v2: Closest element by bisection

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

## Approach: Closest element by bisection

> In the sorted second array, only the neighbours of the search position can be close enough.

**Lower bound.** Sort `arr2`. For `x`, find the first element that is at least `x - d`. If it does not exist or is above `x + d`, nothing lies in the interval.

* Time: **O((n + m) log m)** — sorting and one search per element.
* Space: **O(m)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1385/v2/DistanceValue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1385/v2/DistanceValueTest.java` | JUnit 6 tests |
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

* [v1-compare-all-pairs](../v1-compare-all-pairs/README.md): Compare all pairs (`O(n · m)` time, `O(1)` space)
