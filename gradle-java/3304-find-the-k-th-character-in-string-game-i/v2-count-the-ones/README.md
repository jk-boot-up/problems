# 3304. Find the K-th Character in String Game I — v2: Count the ones

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-k-th-character-in-string-game-i/)

## Problem

Begin with `"a"`. In each operation, append the string in which every letter is replaced by its successor (`z` by `a`): `a`, `ab`, `abbc`, … Return the `k`-th letter, counted from 1.

**Example**
```
k = 5  → 'b'
k = 10 → 'c'
```

**Constraints**
* `1 <= k <= 500`

## Approach: Count the ones

> Each set bit of k − 1 means one jump from the second half to the first, which costs one letter.

**Binary positions.** Count positions from 0. In a string of length `2^b`, position `p` in the second half is the successor of position `p - 2^(b-1)`. This removes the highest bit and adds 1 to the letter. So the letter is `a` plus the number of set bits of `k - 1`.

* Time: **O(log k)** — one step per bit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3304/v2/StringGameCharacter.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3304/v2/StringGameCharacterTest.java` | JUnit 6 tests |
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

* [v1-build-the-string](../v1-build-the-string/README.md): Build the string (`O(k)` time, `O(k)` space)
