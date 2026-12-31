# 546. Remove Boxes — v2: Interval DP with a carried group

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-boxes/)

## Problem

In each round remove `k >= 1` neighbouring boxes of one colour for `k * k` points. Return the maximum total for removing all boxes.

**Example**
```
[1,3,2,2,2,3,4,3,1] → 23
[1,1,1]             → 9
```

**Constraints**
* `1 <= boxes.length <= 100`

## Approach: Interval DP with a carried group

> Remember how many boxes of the same colour wait to the left of the interval, ready to be removed with its first box.

**State (l, r, k).** `best(l, r, k)` is the most points for `boxes[l..r]` when `k` boxes of colour `boxes[l]` are attached to the left. Either remove these `k + 1` boxes now, or first clear the boxes between `l` and a later box `m` of the same colour, so that the group grows to `k + 1`
and joins `m`.

* Time: **O(n⁴)** — n³ states with up to n choices for `m`.
* Space: **O(n³)** — the memo.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0546/v2/RemoveBoxes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0546/v2/RemoveBoxesTest.java` | JUnit 6 tests |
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

* [v1-try-every-removal](../v1-try-every-removal/README.md): Try every removal (`O(n!)` time, `O(n²)` space)
