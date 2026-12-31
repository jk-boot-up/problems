# 1718. Construct the Lexicographically Largest Valid Sequence — v2: Largest number first

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-the-lexicographically-largest-valid-sequence/)

## Problem

Build a sequence from the numbers `1 … n`: 1 occurs once, every other number `i` occurs twice at the distance `i`. Return the lexicographically largest one.

**Example**
```
n = 3 → [3,1,2,3,2]
n = 5 → [5,3,1,4,3,5,2,4,2]
```

**Constraints**
* `1 <= n <= 20`

## Approach: Largest number first

> Fill the places from left to right and always try the largest unused number first.

**Backtracking in the right order.** The sequence has `2n - 1` places. At the first free place, try the numbers from `n` down to 1. A number `i > 1` also needs the place `i` further to the right. Because larger numbers are tried first, the first complete sequence is the largest one.

* Time: **O(n!)** — in the worst case; in practice, the first solution is found quickly.
* Space: **O(n)** — sequence, marks and recursion.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1718/v2/DistancedSequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1718/v2/DistancedSequenceTest.java` | JUnit 6 tests |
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

* [v1-generate-all-and-compare](../v1-generate-all-and-compare/README.md): Generate all and compare (`O((2n)^n)` time, `O(n)` space)
