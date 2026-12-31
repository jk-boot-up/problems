# 2073. Time Needed to Buy Tickets — v1: Simulate the queue

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-needed-to-buy-tickets/)

## Problem

In each second, the person at the front buys one ticket and goes to the end of the line, or leaves if no more are needed. Return the time until person `k` has bought all tickets.

**Example**
```
tickets = [2,3,2], k = 2   → 6
tickets = [5,1,1,1], k = 0 → 8
```

**Constraints**
* `1 <= n, tickets[i] <= 100`

## Approach: Simulate the queue

> Play every second with a real queue.

**Queue of indices.** Take the front person, count one second, and put them back if they need more tickets.

* Time: **O(n · t)** — `t` is the largest number of tickets.
* Space: **O(n)** — queue and remaining tickets.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2073/v1/TicketQueue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2073/v1/TicketQueueTest.java` | JUnit 6 tests |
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

* [v2-count-what-each-person-buys](../v2-count-what-each-person-buys/README.md): Count what each person buys (`O(n)` time, `O(1)` space)
