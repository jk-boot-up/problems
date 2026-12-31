# 2029. Stone Game IX — v2: Only the remainders count

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stone-game-ix/)

## Problem

Alice and Bob remove one stone in turn; Alice begins. Whoever makes the sum of all removed stones divisible by 3 loses. If no stones are left, Bob wins. Both play perfectly. Return whether Alice wins.

**Example**
```
[2,1]       → true
[2]         → false
[5,1,2,4,3] → false
```

**Constraints**
* up to `10^5` stones

## Approach: Only the remainders count

> After the first stone, the safe moves are forced; count the stones by remainder and decide directly.

**Forced sequence.** Only the remainders by 3 matter. Without zeros, the game after a first 1 must go `1, 1, 2, 1, 2, …`, and after a first 2 `2, 2, 1, 2, 1, …`. A stone with remainder 0 only passes the turn to the other player.
**Even number of zeros.** They cancel out. Alice begins with the rarer kind and wins if both kinds exist.
**Odd number of zeros.** The roles are swapped once. Alice needs one kind to be more than 2 stones ahead.

* Time: **O(n)** — counting.
* Space: **O(1)** — three counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2029/v2/StoneGameNine.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2029/v2/StoneGameNineTest.java` | JUnit 6 tests |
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

* [v1-play-all-games](../v1-play-all-games/README.md): Play all games (`O(n³)` time, `O(n³)` space)
