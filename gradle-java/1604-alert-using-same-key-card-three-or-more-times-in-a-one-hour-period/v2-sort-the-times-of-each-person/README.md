# 1604. Alert Using Same Key-Card Three or More Times in a One Hour Period — v2: Sort the times of each person

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/)

## Problem

`keyName[i]` used the key-card at `keyTime[i]` (`"HH:MM"`, all on one day). Return the names, in alphabetical order, of everybody who used it at least three times within one hour (60 minutes included).

**Example**
```
daniel 10:00, 10:40, 11:00; luis 09:00, 11:00, 13:00, 15:00 → ["daniel"]
alice 12:01, 12:00, 18:00; bob 21:00, 21:20, 21:30, 23:00   → ["bob"]
```

**Constraints**
* up to `10^5` uses

## Approach: Sort the times of each person

> Three uses within an hour are three neighbours in the sorted times.

**Group and sort.** Collect the minutes since midnight per name and sort them. If any three uses lie within an hour, then so do three consecutive ones: check `times[i] - times[i - 2] <= 60`. A `TreeMap` delivers the names in order.

* Time: **O(n log n)** — sorting names and times.
* Space: **O(n)** — the groups.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1604/v2/KeyCardAlert.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1604/v2/KeyCardAlertTest.java` | JUnit 6 tests |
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

* [v1-sort-all-records-together](../v1-sort-all-records-together/README.md): Sort all records together (`O(n log n)` time, `O(n)` space)
