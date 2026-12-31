# 821. Shortest Distance to a Character — v1: Search from each index

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-distance-to-a-character/)

## Problem

For each index of `s`, return the distance to the closest occurrence of the character `c`, which occurs at least once.

**Example**
```
"loveleetcode", 'e' → [3,2,1,0,1,0,0,1,2,2,1,0]
"aaab", 'b'         → [3,2,1,0]
```

**Constraints**
* `1 <= s.length <= 10^4`

## Approach: Search from each index

> Go outwards from every index until the character appears.

**Brute force.** Check distance 0, 1, 2, … on both sides.

* Time: **O(n²)** — up to `n` steps per index.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0821/v1/DistanceToCharacter.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0821/v1/DistanceToCharacterTest.java` | JUnit 6 tests |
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

* [v2-two-passes](../v2-two-passes/README.md): Two passes (`O(n)` time, `O(1)` space)
