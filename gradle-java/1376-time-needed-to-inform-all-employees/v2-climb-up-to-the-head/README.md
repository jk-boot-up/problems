# 1376. Time Needed to Inform All Employees — v2: Climb up to the head

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-needed-to-inform-all-employees/)

## Problem

A company has `n` employees; `manager[i]` is the direct manager of `i` (`-1` for the head, `headID`). Starting with the head, each manager
needs `informTime[i]` minutes to tell all direct reports, who then pass it on. Return the minutes until everyone knows.

**Example**
```
n = 6, headID = 2, manager = [2,2,-1,2,2,2], informTime = [0,0,1,0,0,0] → 1
n = 7, headID = 6, manager = [1,2,3,4,5,6,-1], informTime = [0,6,5,4,3,2,1] → 21
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Climb up to the head

> Add the times on the way up and store them, so that no way is walked again.

**Reuse the input arrays.** For each employee, the first walk adds the times of all managers above. The second walk stores for every person on the way when their own team is informed, and removes the link to the manager. Later walks end there. The answer is the latest time of all.

* Time: **O(n)** — each link is walked at most twice.
* Space: **O(1)** — the input arrays are overwritten.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1376/v2/TimeToInform.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1376/v2/TimeToInformTest.java` | JUnit 6 tests |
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

* [v1-bfs-down-the-management-tree](../v1-bfs-down-the-management-tree/README.md): BFS down the management tree (`O(n)` time, `O(n)` space)
