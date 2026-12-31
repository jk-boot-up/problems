# 717. 1-bit and 2-bit Characters — v2: Jump over the characters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/1-bit-and-2-bit-characters/)

## Problem

Characters are encoded as `0`, `10` or `11`. `bits` ends with 0. Return whether the last character must be the single `0`.

**Example**
```
[1,0,0]   → true
[1,1,1,0] → false
```

**Constraints**
* `1 <= bits.length <= 1000`

## Approach: Jump over the characters

> A 1 starts a character of two bits, a 0 stands alone.

**Unique decoding.** From the left, each bit tells how long the character is: move by 2 after a 1, by 1 after a 0. The question is whether the pointer lands on the last index or jumps over it.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0717/v2/OneBitCharacter.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0717/v2/OneBitCharacterTest.java` | JUnit 6 tests |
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

* [v1-count-the-ones-at-the-end](../v1-count-the-ones-at-the-end/README.md): Count the ones at the end (`O(n)` time, `O(1)` space)
