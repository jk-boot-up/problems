# 1888. Minimum Number of Flips to Make the Binary String Alternating — v2: Rotate the counter, not the string

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/)

## Problem

Two operations are allowed on the binary string `s`: move the first character to the end (free), or flip any character (cost 1). Return the lowest cost to make `s` alternating.

**Example**
```
"111000" → 2
"010"    → 0
"1110"   → 1
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Rotate the counter, not the string

> Moving a character to the end changes the number of wrong places by at most one.

**Window over the doubled string.** Count the characters that differ from `0101…`. The other pattern `1010…` differs at all other places, so its cost is `n - wrong`. A rotation removes index `i` and adds the same character at index `i + n`. For even `n`, nothing changes; for odd `n`, the character now belongs to the other parity.

* Time: **O(n)** — constant work per rotation.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1888/v2/AlternatingRotation.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1888/v2/AlternatingRotationTest.java` | JUnit 6 tests |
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

* [v1-count-for-each-rotation](../v1-count-for-each-rotation/README.md): Count for each rotation (`O(n²)` time, `O(1)` space)
