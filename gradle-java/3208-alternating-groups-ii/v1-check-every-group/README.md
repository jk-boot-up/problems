# 3208. Alternating Groups II — v1: Check every group

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alternating-groups-ii/)

## Problem

`colors` is a circle of red (0) and blue (1) tiles. Count the groups of `k` neighbouring tiles whose colours alternate.

**Example**
```
[0,1,0,1,0], k = 3     → 3
[0,1,0,0,1,0,1], k = 6 → 2
[1,1,0,1], k = 4       → 0
```

**Constraints**
* `3 <= k <= colors.length <= 10^5`

## Approach: Check every group

> Test the k tiles from each start.

**Brute force.** For each start, compare all neighbours inside the group.

* Time: **O(n · k)** — up to `k - 1` comparisons per start.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3208/v1/AlternatingGroups.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3208/v1/AlternatingGroupsTest.java` | JUnit 6 tests |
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

* [v2-length-of-the-alternating-run](../v2-length-of-the-alternating-run/README.md): Length of the alternating run (`O(n + k)` time, `O(1)` space)
