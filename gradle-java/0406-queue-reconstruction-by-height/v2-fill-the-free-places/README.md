# 406. Queue Reconstruction by Height — v2: Fill the free places

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/queue-reconstruction-by-height/)

## Problem

Each person is `[h, k]`: height `h`, and exactly `k` people **in front** of them have height `>= h`. Reconstruct the queue from a shuffled
list.

**Example**
```
[[7,0],[4,4],[7,1],[5,0],[6,1],[5,2]] → [[5,0],[7,0],[5,2],[6,1],[4,4],[7,1]]
```

**Constraints**
* `1 <= n <= 2000`; a valid queue always exists

## Approach: Fill the free places

> Place the shortest person first and count free places.

**The other way around.** All who come later are at least as tall, so they will count for the person who is placed now. A person with `k` therefore needs exactly `k` free places in front. For equal heights, the larger `k` comes first. Nobody is moved afterwards.

* Time: **O(n²)** — a search for the place per person.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0406/v2/QueueReconstruction.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0406/v2/QueueReconstructionTest.java` | JUnit 6 tests |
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

* [v1-sort-tall-first-insert-at-k](../v1-sort-tall-first-insert-at-k/README.md): Sort tall-first, insert at k (`O(n²)` time, `O(n)` space)
