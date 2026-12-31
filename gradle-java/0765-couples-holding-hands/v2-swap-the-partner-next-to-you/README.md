# 765. Couples Holding Hands — v2: Swap the partner next to you

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/couples-holding-hands/)

## Problem

`2n` people sit in a row of sofas for two. Person `2k` and person `2k + 1` are a couple. Return the fewest swaps of two people so that each couple shares a sofa.

**Example**
```
[0,2,1,3] → 1
[3,2,0,1] → 0
```

**Constraints**
* `2 <= n <= 30`

## Approach: Swap the partner next to you

> Go sofa by sofa and bring in the missing partner with one swap.

**Fix one sofa per swap.** Keep the first person of a sofa and swap the partner into the second seat. Couples that are mixed up over `k` sofas need exactly `k - 1` swaps, because each swap can separate at most one sofa from such a group. The greedy way does just that. `x ^ 1` is the partner of `x`; a position array finds them at once.

* Time: **O(n)** — one step per sofa.
* Space: **O(n)** — positions of the people.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0765/v2/CouplesHoldingHands.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0765/v2/CouplesHoldingHandsTest.java` | JUnit 6 tests |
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

* [v1-union-find-over-couples](../v1-union-find-over-couples/README.md): Union find over couples (`O(n log n)` time, `O(n)` space)
