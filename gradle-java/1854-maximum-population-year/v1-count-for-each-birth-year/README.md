# 1854. Maximum Population Year — v1: Count for each birth year

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-population-year/)

## Problem

`logs[i] = [birth, death]`; a person counts from the year of birth up to the year before death. Return the earliest year with the largest population.

**Example**
```
[[1993,1999],[2000,2010]]             → 1993
[[1950,1961],[1960,1971],[1970,1981]] → 1960
```

**Constraints**
* `1 <= logs.length <= 100`, years 1950 to 2050

## Approach: Count for each birth year

> The population is largest in some year of birth; count the living people there.

**Candidates.** The population only rises when somebody is born, so the earliest maximum is a birth year. Count for each of them; for ties, take the earlier one.

* Time: **O(n²)** — `n` candidates, `n` people each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1854/v1/MaximumPopulationYear.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1854/v1/MaximumPopulationYearTest.java` | JUnit 6 tests |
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

* [v2-births-and-deaths-per-year](../v2-births-and-deaths-per-year/README.md): Births and deaths per year (`O(n)` time, `O(1)` space)
