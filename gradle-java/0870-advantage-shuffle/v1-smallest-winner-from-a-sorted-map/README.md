# 870. Advantage Shuffle — v1: Smallest winner from a sorted map

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/advantage-shuffle/)

## Problem

Rearrange `nums1` so that as many indices as possible have `nums1[i] > nums2[i]`. Return any best arrangement.

**Example**
```
[2,7,11,15], [1,10,4,11]   → [2,11,7,15]
[12,24,8,32], [13,25,32,11] → [24,32,8,12]
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Smallest winner from a sorted map

> For each opponent, take the smallest of our numbers that is larger.

**TreeMap as a multiset.** `higherKey` finds the cheapest winner; if there is none, use the smallest number, which is the least useful for others. The opponents can be handled in any order.

* Time: **O(n log n)** — tree operations per element.
* Space: **O(n)** — the map.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0870/v1/AdvantageShuffle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0870/v1/AdvantageShuffleTest.java` | JUnit 6 tests |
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

* [v2-strongest-against-strongest](../v2-strongest-against-strongest/README.md): Strongest against strongest (`O(n log n)` time, `O(n)` space)
