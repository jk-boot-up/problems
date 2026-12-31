# 2560. House Robber IV — v2: Search the capability

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/house-robber-iv/)

## Problem

A robber never robs two neighbouring houses and takes at least `k` houses. The capability is the largest amount taken from a single house. Return the smallest possible capability.

**Example**
```
[2,3,5,9], k = 2   → 5
[2,7,9,3,1], k = 2 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`, `k <= (n + 1) / 2`

## Approach: Search the capability

> For a given limit, greedily rob every allowed house; find the smallest limit that reaches k.

**Binary search on the answer.** With a limit `c`, take each house with `nums[i] <= c` as early as possible and skip the next one; this gives the most houses. More limit never means fewer houses, so search for the smallest `c` that allows `k`.

* Time: **O(n log V)** — `V` is the largest amount.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2560/v2/HouseRobberFour.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2560/v2/HouseRobberFourTest.java` | JUnit 6 tests |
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

* [v1-dp-over-houses-and-count](../v1-dp-over-houses-and-count/README.md): DP over houses and count (`O(n · k)` time, `O(k)` space)
