# 1652. Defuse the Bomb — v2: Circular window

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/defuse-the-bomb/)

## Problem

Replace every number of a circular array at the same time: by the sum of the next `k` numbers if `k > 0`, of the previous `-k` numbers if `k < 0`, and by 0 if `k == 0`.

**Example**
```
[5,7,1,4], k = 3  → [12,10,16,13]
[1,2,3,4], k = 0  → [0,0,0,0]
[2,4,9,3], k = -2 → [12,5,6,13]
```

**Constraints**
* `1 <= n <= 100`, `|k| < n`

## Approach: Circular window

> The sum for the next position is the old one plus one new and minus one old number.

**One window for both signs.** For position 0 the window is `1..k` or `n + k..n - 1`. Compute its sum, then move it: add the number after its end, subtract its first one, with indices modulo `n`.

* Time: **O(n)** — constant work per position.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1652/v2/DefuseTheBomb.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1652/v2/DefuseTheBombTest.java` | JUnit 6 tests |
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

* [v1-add-up-every-window](../v1-add-up-every-window/README.md): Add up every window (`O(n · |k|)` time, `O(n)` space)
