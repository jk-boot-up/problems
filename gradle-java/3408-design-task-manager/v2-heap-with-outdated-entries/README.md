# 3408. Design Task Manager — v2: Heap with outdated entries

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-task-manager/)

## Problem

Tasks are `[userId, taskId, priority]`. Support `add(userId, taskId, priority)`, `edit(taskId, newPriority)`, `rmv(taskId)` and `execTop()`, which removes the task with the highest priority (for ties, the highest `taskId`) and returns its user, or -1 if there is none.

**Example**
```
tasks = [[1,101,10],[2,102,20],[3,103,15]]
add(4,104,5), edit(102,8), execTop() → 3, rmv(101), add(5,105,15), execTop() → 5
```

**Constraints**
* up to `10^5` tasks and `2 * 10^5` calls

## Approach: Heap with outdated entries

> Changes add a new entry; old ones are recognized and skipped at the top.

**Lazy deletion.** A map holds the current user and priority of each task. `edit` updates the map and adds a new heap entry; `rmv` only deletes from the map. `execTop` removes entries until one agrees with the map.

* Time: **O(log n)** — amortized per call; every entry is removed once.
* Space: **O(n + c)** — tasks and up to one entry per change.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3408/v2/TaskManager.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3408/v2/TaskManagerTest.java` | JUnit 6 tests |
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

* [v1-sorted-set](../v1-sorted-set/README.md): Sorted set (`O(log n)` time, `O(n)` space)
