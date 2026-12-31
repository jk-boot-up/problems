# 2956. Find Common Elements Between Two Arrays — v1: Search in the other array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-common-elements-between-two-arrays/)

## Problem

Return `[a, b]`: `a` is the number of indices in `nums1` whose value occurs in `nums2`, `b` the number of indices in `nums2` whose value occurs in `nums1`.

**Example**
```
[2,3,2], [1,2]             → [2,1]
[4,3,2,3,1], [2,2,5,2,3,6] → [3,4]
[3,4,2,3], [1,5]           → [0,0]
```

**Constraints**
* lengths and values from 1 to 100

## Approach: Search in the other array

> For each element, look through the other array.

**Brute force.** One helper, called in both directions.

* Time: **O(n · m)** — a search per element.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2956/v1/CommonElements.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2956/v1/CommonElementsTest.java` | JUnit 6 tests |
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

* [v2-mark-the-values](../v2-mark-the-values/README.md): Mark the values (`O(n + m)` time, `O(1)` space)
