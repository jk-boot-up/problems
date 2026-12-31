# 1626. Best Team With No Conflicts — v2: Prefix maxima in a Fenwick tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Fenwick Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/best-team-with-no-conflicts/)

## Problem

A team must not contain a younger player with a strictly higher score than an older one; equal ages never conflict. Return the largest total score of a team.

**Example**
```
scores = [1,3,5,10,15], ages = [1,2,3,4,5] → 34
scores = [4,5,6,5], ages = [2,1,2,1]       → 16
scores = [1,2,3,5], ages = [8,9,10,1]      → 6
```

**Constraints**
* up to `1000` players, scores up to `10^6`

## Approach: Prefix maxima in a Fenwick tree

> In the order of age, each player extends the best team whose highest score is not above their own.

**Sort by age, then by score.** A valid team is now a sequence with scores that never fall. The best team that ends with score `s` is `s` plus the best one that ends with a score of at most `s`. A Fenwick tree over the ranks of the scores gives this prefix maximum.

* Time: **O(n log n)** — sorting, then one query and one update per player.
* Space: **O(n)** — order, ranks and tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1626/v2/BestTeam.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1626/v2/BestTeamTest.java` | JUnit 6 tests |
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

* [v1-look-at-all-earlier-players](../v1-look-at-all-earlier-players/README.md): Look at all earlier players (`O(n²)` time, `O(n)` space)
