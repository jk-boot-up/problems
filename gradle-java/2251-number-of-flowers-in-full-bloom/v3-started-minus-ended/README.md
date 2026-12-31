# 2251. Number of Flowers in Full Bloom — v3: Started minus ended

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-flowers-in-full-bloom/)

## Problem

Flower `i` blooms from `start` to `end`, both inclusive. Person `j` arrives at time `people[j]`. Return for every person how many flowers are in bloom.

**Example**
```
[[1,6],[3,7],[9,12],[4,13]], people = [2,3,7,11] → [1,2,2,2]
[[1,10],[3,3]], people = [3,3,2]                 → [2,2,1]
```

**Constraints**
* up to `5 * 10^4` flowers and people, times up to `10^9`

## Approach: Started minus ended

> At time t, the open flowers are those that have started, without those that have already ended.

**Two independent counts.** Which start belongs to which end does not matter. Sort all starts and all ends. The number of starts `<= t` minus the number of ends `< t` is the answer; both come from binary search.

* Time: **O((n + p) log n)** — sorting, then two searches per person.
* Space: **O(n)** — two sorted arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2251/v3/FlowersInFullBloom.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2251/v3/FlowersInFullBloomTest.java` | JUnit 6 tests |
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

* [v1-check-every-flower-for-every-person](../v1-check-every-flower-for-every-person/README.md): Check every flower for every person (`O(n · p)` time, `O(1)` space)
* [v2-difference-map](../v2-difference-map/README.md): Difference map (`O((n + p) log n)` time, `O(n)` space)
