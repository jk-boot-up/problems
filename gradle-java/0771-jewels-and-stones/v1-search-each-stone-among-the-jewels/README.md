# 771. Jewels and Stones — v1: Search each stone among the jewels

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jewels-and-stones/)

## Problem

`jewels` lists the letter types that are jewels; `stones` lists your stones. Return how many of your stones are jewels (case-sensitive).

**Example**
```
jewels = "aA", stones = "aAAbbbb" → 3,   jewels = "z", stones = "ZZ" → 0
```

**Constraints**
* `1 <= jewels.length, stones.length <= 50`; letters only.

## Approach: Search each stone among the jewels

> Go through the jewels for every stone.

**Brute force.** This is fast enough, because there are at most 52 different jewels.

* Time: **O(j · s)** — up to `j` comparisons for each of the `s` stones.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0771/v1/JewelsAndStones.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0771/v1/JewelsAndStonesTest.java` | JUnit 6 tests |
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

* [v2-lookup-table](../v2-lookup-table/README.md): Lookup table (`O(j + s)` time, `O(1)` space)
