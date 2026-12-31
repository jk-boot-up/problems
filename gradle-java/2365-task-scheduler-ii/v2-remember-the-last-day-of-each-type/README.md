# 2365. Task Scheduler II — v2: Remember the last day of each type

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/task-scheduler-ii/)

## Problem

Complete the tasks in the given order, one per day. After a task, at least `space` days must pass before the next one of the same type. Return the smallest number of days.

**Example**
```
tasks = [1,2,1,2,3,1], space = 3 → 9
tasks = [5,8,8,5], space = 2     → 6
```

**Constraints**
* `1 <= tasks.length <= 10^5`

## Approach: Remember the last day of each type

> Jump directly to the first day on which the next task is allowed.

**No choice.** The order is fixed, so do each task as early as possible: on the next day, or on `last day of this type + space + 1` if that is later.

* Time: **O(n)** — one map operation per task.
* Space: **O(n)** — one entry per type.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2365/v2/TaskSchedulerInOrder.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2365/v2/TaskSchedulerInOrderTest.java` | JUnit 6 tests |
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

* [v1-look-back-at-recent-tasks](../v1-look-back-at-recent-tasks/README.md): Look back at recent tasks (`O(n · space)` time, `O(n)` space)
