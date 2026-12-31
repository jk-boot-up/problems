# 3494. Find the Minimum Amount of Time to Brew Potions — v1: Finish time of every wizard

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions/)

## Problem

Wizard `i` needs `skill[i] * mana[j]` for potion `j`. Every potion goes through all wizards in order without waiting anywhere, and the potions are brewed in order. Return the smallest total time.

**Example**
```
skill = [1,5,2,4], mana = [5,1,4,2] → 110
skill = [1,1,1], mana = [1,1,1]     → 5
skill = [1,2,3,4], mana = [1,2]     → 21
```

**Constraints**
* `1 <= n, m <= 5000`, values up to `5000`

## Approach: Finish time of every wizard

> Go forward to find the finish of the potion and backward to correct the times of all wizards.

**Simulation in two passes.** Going forward, each wizard begins when both the potion and the wizard are ready. This may contain waiting, but the time at the last wizard is right. Going backward from there, every wizard must finish exactly when the next one begins.

* Time: **O(n · m)** — two passes per potion.
* Space: **O(n)** — one time per wizard.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3494/v1/BrewPotions.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3494/v1/BrewPotionsTest.java` | JUnit 6 tests |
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

* [v2-shortest-distance-between-starts](../v2-shortest-distance-between-starts/README.md): Shortest distance between starts (`O(n · m)` time, `O(1)` space)
