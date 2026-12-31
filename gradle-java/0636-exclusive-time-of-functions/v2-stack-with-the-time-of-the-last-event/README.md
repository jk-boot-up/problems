# 636. Exclusive Time of Functions — v2: Stack with the time of the last event

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/exclusive-time-of-functions/)

## Problem

A single-threaded CPU runs `n` functions. A log line `"id:start:t"` means function `id` starts at the beginning of time `t`; `"id:end:t"` means it ends at the end of time `t`. Calls may nest and recurse. Return the exclusive time of each function,
without the calls it makes.

**Example**
```
n = 2, ["0:start:0","1:start:2","1:end:5","0:end:6"] → [3,4]
n = 1, ["0:start:0","0:start:2","0:end:5","0:start:6","0:end:6","0:end:7"] → [8]
```

**Constraints**
* `1 <= n <= 100`, `2 <= logs.length <= 500`

## Approach: Stack with the time of the last event

> Between two log lines exactly one function runs: the one on top of the stack.

**Charge each gap to the top.** Keep the time from which the running function has not been charged yet. At a start, charge the function on top up to `t`, then push the new one. At an end, charge the top up to and
including `t`, pop it, and continue from `t + 1`.

* Time: **O(m)** — `m` log lines.
* Space: **O(m)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0636/v2/ExclusiveTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0636/v2/ExclusiveTimeTest.java` | JUnit 6 tests |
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

* [v1-subtract-the-time-of-the-children](../v1-subtract-the-time-of-the-children/README.md): Subtract the time of the children (`O(m)` time, `O(m)` space)
