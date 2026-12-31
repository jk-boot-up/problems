# 3020. Find the Maximum Number of Elements in Subset — v1: Count by scanning

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset/)

## Problem

Choose a subset that can be arranged as `x, x², x⁴, …, x^k, …, x⁴, x², x`: the middle occurs once, all others twice. Return its largest size.

**Example**
```
[5,4,1,2,2] → 3   (2, 4, 2)
[1,3,2,4]   → 1
```

**Constraints**
* `2 <= n <= 10^5`, numbers up to `10^9`

## Approach: Count by scanning

> The same steps, but count the copies with a loop.

**Without a map.** Each question "how many x are there?" goes through the whole array.

* Time: **O(n²)** — at most five scans for each number.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3020/v1/SquarePattern.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3020/v1/SquarePatternTest.java` | JUnit 6 tests |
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

* [v2-follow-the-squares](../v2-follow-the-squares/README.md): Follow the squares (`O(n)` time, `O(n)` space)
