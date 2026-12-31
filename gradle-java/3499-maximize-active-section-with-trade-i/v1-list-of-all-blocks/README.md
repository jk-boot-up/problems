# 3499. Maximize Active Section with Trade I — v1: List of all blocks

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-active-section-with-trade-i/)

## Problem

`1` is an active section. One trade first turns a block of ones that is surrounded by zeros into zeros, then a block of zeros that is surrounded by ones into ones. For the borders, imagine an additional `1` at both ends. Return the largest number of active sections after at most one trade.

**Example**
```
"01"      → 1
"0100"    → 4
"1000100" → 7
"01010"   → 4
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: List of all blocks

> Store the lengths of the zero blocks, then test each neighbouring pair.

**Two steps.** Splitting at the ones gives the zero blocks; empty parts between neighbouring ones are ignored.

* Time: **O(n)** — splitting and one pass.
* Space: **O(n)** — the blocks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3499/v1/ActiveSectionTrade.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3499/v1/ActiveSectionTradeTest.java` | JUnit 6 tests |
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

* [v2-two-neighbouring-gaps](../v2-two-neighbouring-gaps/README.md): Two neighbouring gaps (`O(n)` time, `O(1)` space)
