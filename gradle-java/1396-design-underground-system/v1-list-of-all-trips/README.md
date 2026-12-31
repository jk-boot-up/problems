# 1396. Design Underground System — v1: List of all trips

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-underground-system/)

## Problem

Implement `UndergroundSystem`:

* `checkIn(int id, String station, int t)` and `checkOut(int id, String station, int t)` — a customer can be checked in to one place at a
  time.
* `double getAverageTime(String start, String end)` — the average time of all completed trips from `start` to `end` (at least one exists).

**Example**
```
checkIn(45,"Leyton",3); checkIn(32,"Paradise",8); checkIn(27,"Leyton",10);
checkOut(45,"Waterloo",15); checkOut(27,"Waterloo",20); checkOut(32,"Cambridge",22);
getAverageTime("Paradise","Cambridge") → 14.0
getAverageTime("Leyton","Waterloo") → 11.0
```

**Constraints**
* Up to `2 * 10^4` calls; station names are 1–10 letters

## Approach: List of all trips

> Store every finished trip and compute the average when it is asked for.

**No preparation.** `checkOut` searches the open trip of the person from the end of the list. The average reads all trips. The single trips stay available, but only sums and counts are needed.

* Time: **O(P)** — for `checkOut` and `getAverageTime` with `P` trips so far; O(1) for `checkIn`.
* Space: **O(P)** — all trips.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1396/v1/UndergroundSystem.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1396/v1/UndergroundSystemTest.java` | JUnit 6 tests |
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

* [v2-two-hash-maps](../v2-two-hash-maps/README.md): Two hash maps (`O(L)` time, `O(P + S²)` space)
