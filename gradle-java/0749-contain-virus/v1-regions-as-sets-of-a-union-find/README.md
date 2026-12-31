# 749. Contain Virus — v1: Regions as sets of a union-find

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/contain-virus/)

## Problem

Infected cells (1) spread every night to all neighbouring healthy cells (0) unless a wall is in between. Each day, one region can be surrounded completely with walls: the one that would infect the most healthy cells next. Return the number of walls used until the virus is contained or everything is infected.

**Example**
```
[[0,1,0,0,0,0,0,1],[0,1,0,0,0,0,0,1],[0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0]] → 10
[[1,1,1],[1,0,1],[1,1,1]]                                                 → 4
```

**Constraints**
* up to `50 × 50` cells; the region to choose is always unique

## Approach: Regions as sets of a union-find

> Join infected neighbours, then let every healthy cell look at the regions around it.

**Look from the healthy side.** Each day, a union-find joins neighbouring infected cells. Every healthy cell then looks at its four neighbours: each infected one needs a wall, and each different region counts the cell as threatened once. After choosing the worst region, a healthy cell becomes infected if any other region touches it. No lists of cells and no recursion over the grid are needed.

* Time: **O(d · m · n)** — `d` days, at most about `m + n`; the union-find steps are practically constant.
* Space: **O(m · n)** — parents, counters and the next state.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0749/v1/ContainVirus.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0749/v1/ContainVirusTest.java` | JUnit 6 tests |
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

* [v2-simulate-day-by-day](../v2-simulate-day-by-day/README.md): Simulate day by day (`O(d · m · n)` time, `O(m · n)` space)
