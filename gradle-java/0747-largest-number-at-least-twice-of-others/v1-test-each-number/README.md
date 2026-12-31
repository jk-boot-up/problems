# 747. Largest Number At Least Twice of Others — v1: Test each number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-number-at-least-twice-of-others/)

## Problem

The largest value in `nums` is unique. Return its index if it is at least twice every other value, otherwise `-1`.

**Example**
```
[3,6,1,0] → 1,   [1,2,3,4] → -1
```

**Constraints**
* `2 <= nums.length <= 50`

## Approach: Test each number

> Compare the double of all others with each candidate.

**Brute force.** At most one number can be twice as large as every other one. For most candidates, the test ends early.

* Time: **O(n²)** — a full comparison for each candidate in the worst case.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0747/v1/LargestAtLeastTwice.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0747/v1/LargestAtLeastTwiceTest.java` | JUnit 6 tests |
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

* [v2-track-the-top-two](../v2-track-the-top-two/README.md): Track the top two (`O(n)` time, `O(1)` space)
