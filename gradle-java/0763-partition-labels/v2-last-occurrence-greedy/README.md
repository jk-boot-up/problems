# 763. Partition Labels — v2: Last-occurrence greedy

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-labels/)

## Problem

Split `s` into as many parts as possible so that each letter appears in at most one part. Return the part sizes in order.

**Example**
```
"ababcbacadefegdehijhklij" → [9,7,8]
"eccbbbbdec"               → [10]
```

**Constraints**
* `1 <= s.length <= 500`; lowercase letters.

## Approach: Last-occurrence greedy

> A part must extend at least to the last occurrence of every letter it contains; cut as soon as that reach is met.

**Reach.** Record each letter's last index. Scan, extending `end = max(end, last[c])`; when `i == end`, the part is closed.

* Time: **O(n)** — two passes.
* Space: **O(1)** — 26 last indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0763/v2/PartitionLabels.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0763/v2/PartitionLabelsTest.java` | JUnit 6 tests |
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

* [v1-merge-the-areas-of-the-letters](../v1-merge-the-areas-of-the-letters/README.md): Merge the areas of the letters (`O(26 · n)` time, `O(1)` space)
