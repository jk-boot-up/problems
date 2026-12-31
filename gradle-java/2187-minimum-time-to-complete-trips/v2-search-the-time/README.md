# 2187. Minimum Time to Complete Trips — v2: Search the time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-to-complete-trips/)

## Problem

Bus `i` needs `time[i]` per trip and drives without pause; all buses drive independently. Return the shortest time in which they complete at least `totalTrips` trips together.

**Example**
```
time = [1,2,3], totalTrips = 5 → 3
time = [2], totalTrips = 1     → 2
```

**Constraints**
* `1 <= time.length <= 10^5`, `1 <= time[i], totalTrips <= 10^7`

## Approach: Search the time

> In a given time, the number of trips is easy to count, and it never falls with more time.

**Binary search on the answer.** In time `t`, bus `i` makes `⌊t / time[i]⌋` trips. The fastest bus alone needs `min · totalTrips`, which is the upper bound; it also keeps the sum of trips small enough for a `long`.

* Time: **O(n log(min · total))** — up to 47 rounds over all buses.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2187/v2/MinimumTripTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2187/v2/MinimumTripTimeTest.java` | JUnit 6 tests |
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

* [v1-next-finished-trip-from-a-heap](../v1-next-finished-trip-from-a-heap/README.md): Next finished trip from a heap (`O(k log n)` time, `O(n)` space)
