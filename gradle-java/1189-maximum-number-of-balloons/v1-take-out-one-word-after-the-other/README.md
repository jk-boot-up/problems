# 1189. Maximum Number of Balloons — v1: Take out one word after the other

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-balloons/)

## Problem

Using each character of `text` at most once, how many times can you form the word `"balloon"`?

**Example**
```
"nlaebolko" → 1,   "loonbalxballpoon" → 2,   "leetcode" → 0
```

**Constraints**
* `1 <= text.length <= 10^4`

## Approach: Take out one word after the other

> Remove the letters of "balloon" from the text until one is missing.

**Simulation.** `indexOf` searches each letter. If one is not found, the last word cannot be completed.

* Time: **O(n²)** — up to `n` removals with a search and a shift; the counters of the next version avoid this.
* Space: **O(n)** — the changeable text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1189/v1/MaximumBalloons.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1189/v1/MaximumBalloonsTest.java` | JUnit 6 tests |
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

* [v2-letter-counts](../v2-letter-counts/README.md): Letter counts (`O(n)` time, `O(1)` space)
