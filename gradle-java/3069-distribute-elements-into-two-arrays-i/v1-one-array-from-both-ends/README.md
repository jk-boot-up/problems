# 3069. Distribute Elements Into Two Arrays I — v1: One array from both ends

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-elements-into-two-arrays-i/)

## Problem

The first number goes to `arr1`, the second to `arr2`. Every further number goes to `arr1` if the last element of `arr1` is larger than that of `arr2`, otherwise to `arr2`. Return `arr1` followed by `arr2`.

**Example**
```
[2,1,3]   → [2,3,1]
[5,4,3,8] → [5,3,4,8]
```

**Constraints**
* `3 <= nums.length <= 50`, all numbers differ

## Approach: One array from both ends

> Write arr1 from the left and arr2 from the right, then turn the right part around.

**Only the result array.** The last elements are next to the free gap in the middle. In the end, the second part is in reverse order.

* Time: **O(n)** — one pass and one reversal.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3069/v1/DistributeElements.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3069/v1/DistributeElementsTest.java` | JUnit 6 tests |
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

* [v2-two-lists](../v2-two-lists/README.md): Two lists (`O(n)` time, `O(n)` space)
