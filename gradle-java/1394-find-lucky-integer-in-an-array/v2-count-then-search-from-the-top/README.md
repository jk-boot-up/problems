# 1394. Find Lucky Integer in an Array — v2: Count, then search from the top

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-lucky-integer-in-an-array/)

## Problem

An integer is lucky if it occurs exactly as often as its value. Return the largest lucky integer in `arr`, or -1.

**Example**
```
[2,2,3,4]     → 2
[1,2,2,3,3,3] → 3
[2,2,2,3,3]   → -1
```

**Constraints**
* `1 <= arr.length <= 500`, `1 <= arr[i] <= 500`

## Approach: Count, then search from the top

> Compare each value with its own counter, starting with the largest.

**Counters.** A value larger than `n` can never be lucky, so `n + 1` counters are enough. Go from the largest index down; the first one with `count[v] == v` is the answer.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1394/v2/LuckyInteger.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1394/v2/LuckyIntegerTest.java` | JUnit 6 tests |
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

* [v1-sort-and-measure-groups](../v1-sort-and-measure-groups/README.md): Sort and measure groups (`O(n log n)` time, `O(n)` space)
