# 2050. Parallel Courses III — v2: Topological order with finish times

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/parallel-courses-iii/)

## Problem

Course `i` takes `time[i - 1]` months. `relations[j] = [a, b]` means `a` must be finished before `b` starts. Any number of courses can run at once. Return the fewest months to finish all.

**Example**
```
n = 3, [[1,3],[2,3]], time = [3,2,5]                         → 8
n = 5, [[1,5],[2,5],[3,5],[3,4],[4,5]], time = [1,2,3,4,5]   → 12
```

**Constraints**
* `1 <= n <= 5 * 10^4`, no cycles

## Approach: Topological order with finish times

> A course can start when its slowest prerequisite is finished.

**Longest path in a DAG.** Process courses in topological order. When a course is finished at `end`, each following course cannot start before `end`; keep the maximum. A course whose last prerequisite is done goes into the queue. The latest end is the answer.

* Time: **O(n + e)** — each course and relation once.
* Space: **O(n + e)** — neighbour lists and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2050/v2/ParallelCoursesIII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2050/v2/ParallelCoursesIIITest.java` | JUnit 6 tests |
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

* [v1-memoized-dfs](../v1-memoized-dfs/README.md): Memoized DFS (`O(n + e)` time, `O(n + e)` space)
