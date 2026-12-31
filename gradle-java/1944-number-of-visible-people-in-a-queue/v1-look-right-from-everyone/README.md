# 1944. Number of Visible People in a Queue — v1: Look right from everyone

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-visible-people-in-a-queue/)

## Problem

People with distinct `heights` stand in a queue. Person `i` sees person `j > i` if everyone between them is shorter than both. Return how many people each one sees
to their right.

**Example**
```
[10,6,8,5,11,9] → [3,1,2,1,1,0]
[5,1,2,3,10]    → [4,1,1,1,0]
```

**Constraints**
* `1 <= n <= 10^5`, heights are distinct

## Approach: Look right from everyone

> For each person walk to the right, counting everyone taller than all people passed so far.

**Simulate looking.** Keep the tallest height between. Person `j` is visible if taller than that; stop after the first person taller than the viewer.

* Time: **O(n²)** — one walk per person.
* Space: **O(1)** — besides the answer.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1944/v1/VisiblePeopleInQueue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1944/v1/VisiblePeopleInQueueTest.java` | JUnit 6 tests |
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

* [v2-monotonic-stack-from-the-right](../v2-monotonic-stack-from-the-right/README.md): Monotonic stack from the right (`O(n)` time, `O(n)` space)
