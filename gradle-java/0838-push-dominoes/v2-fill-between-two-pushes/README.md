# 838. Push Dominoes — v2: Fill between two pushes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/push-dominoes/)

## Problem

`L` and `R` are dominoes pushed to the left or right at the same time, `.` stands upright. Falling dominoes push their neighbours second by second; if one is hit from both sides at once, it stays upright. Return the final state.

**Example**
```
"RR.L"           → "RR.L"
".L.R...LR..L.." → "LL.RR.LLRRLL.."
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Fill between two pushes

> What happens between two pushed dominoes depends only on these two.

**Four cases.** Imagine an `L` before the start and an `R` after the end. Between equal pushes, everything falls in this direction. Between `L … R`, nothing happens. Between `R … L`, both halves fall towards each other; with an odd number, the middle one stays.

* Time: **O(n)** — each gap is filled once.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0838/v2/PushDominoes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0838/v2/PushDominoesTest.java` | JUnit 6 tests |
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

* [v1-second-by-second](../v1-second-by-second/README.md): Second by second (`O(n²)` time, `O(n)` space)
