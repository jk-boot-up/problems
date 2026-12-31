# 2696. Minimum String Length After Removing Substrings — v1: Replace again and again

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-string-length-after-removing-substrings/)

## Problem

In one operation, remove any occurrence of `"AB"` or `"CD"` from the string; the rest is joined again. Return the smallest possible length.

**Example**
```
"ABFCACDB" → 2
"ACBBD"    → 5
```

**Constraints**
* up to `100` uppercase letters

## Approach: Replace again and again

> Remove all visible pairs until the string does not change.

**Simulation.** Each round of `replace` can create new pairs, so repeat it.

* Time: **O(n²)** — up to `n / 2` rounds with one pass each.
* Space: **O(n)** — the new strings.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2696/v1/MinimumLengthAfterRemoval.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2696/v1/MinimumLengthAfterRemovalTest.java` | JUnit 6 tests |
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

* [v2-stack](../v2-stack/README.md): Stack (`O(n)` time, `O(n)` space)
