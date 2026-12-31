# 1876. Substrings of Size Three with Distinct Characters — v1: Window with letter counts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/)

## Problem

Return how many substrings of length three have no repeated letter; equal substrings at different places count separately.

**Example**
```
"xyzzaz"    → 1
"aababcabc" → 4
```

**Constraints**
* `1 <= s.length <= 100`

## Approach: Window with letter counts

> Keep the counts of the window and the number of different letters.

**General form.** This works for any window length: add the new letter, drop the old one, and compare the number of different letters with the length.

* Time: **O(n)** — each letter enters and leaves once.
* Space: **O(1)** — 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1876/v1/GoodSubstringsOfThree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1876/v1/GoodSubstringsOfThreeTest.java` | JUnit 6 tests |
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

* [v2-compare-three-letters](../v2-compare-three-letters/README.md): Compare three letters (`O(n)` time, `O(1)` space)
