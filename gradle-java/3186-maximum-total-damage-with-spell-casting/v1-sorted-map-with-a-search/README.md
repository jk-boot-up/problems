# 3186. Maximum Total Damage With Spell Casting — v1: Sorted map with a search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-total-damage-with-spell-casting/)

## Problem

If a spell with damage `d` is cast, no spell with damage `d - 2`, `d - 1`, `d + 1` or `d + 2` may be cast; equal ones are allowed. Return the largest total damage.

**Example**
```
[1,1,3,4] → 6   (1 + 1 + 4)
[7,1,6,6] → 13  (1 + 6 + 6)
```

**Constraints**
* `1 <= power.length <= 10^5`, `1 <= power[i] <= 10^9`

## Approach: Sorted map with a search

> Keep the best result for each value in a TreeMap and search the last allowed one.

**floorEntry.** A `TreeMap` counts the copies. A second one stores the best total up to each value; `floorEntry(d - 3)` finds the last value that does not conflict.

* Time: **O(n log n)** — tree operations.
* Space: **O(n)** — two maps.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3186/v1/MaximumSpellDamage.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3186/v1/MaximumSpellDamageTest.java` | JUnit 6 tests |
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

* [v2-sorted-values-with-a-second-pointer](../v2-sorted-values-with-a-second-pointer/README.md): Sorted values with a second pointer (`O(n log n)` time, `O(n)` space)
