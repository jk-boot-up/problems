# 935. Knight Dialer — v2: Count per digit, step by step

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/knight-dialer/)

## Problem

A chess knight stands on a digit of a phone pad (rows `123`, `456`, `789`, `*0#`) and makes `n - 1` jumps, always landing on digits. Return how many different numbers of length `n` it can dial, modulo `10^9 + 7`.

**Example**
```
n = 1    → 10
n = 2    → 20
n = 3131 → 136006598
```

**Constraints**
* `1 <= n <= 5000`

## Approach: Count per digit, step by step

> Only the last digit matters; pass the counts along the knight's moves n − 1 times.

**Ten counters.** `ways[d]` is the number of dialled numbers that end at `d`. For one more digit, each `d` receives the counts of all digits from which it can be reached. The moves are symmetrical, so one table serves both directions.

* Time: **O(n)** — about 20 additions per jump.
* Space: **O(1)** — ten counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0935/v2/KnightDialer.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0935/v2/KnightDialerTest.java` | JUnit 6 tests |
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

* [v1-memoized-recursion](../v1-memoized-recursion/README.md): Memoized recursion (`O(n)` time, `O(n)` space)
