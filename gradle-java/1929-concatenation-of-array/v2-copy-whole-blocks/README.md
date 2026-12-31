# 1929. Concatenation of Array — v2: Copy whole blocks

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/concatenation-of-array/)

## Problem

Return `ans` of length `2n` with `ans[i] = ans[i + n] = nums[i]`.

**Example**
```
[1,2,1]   → [1,2,1,1,2,1]
[1,3,2,1] → [1,3,2,1,1,3,2,1]
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Copy whole blocks

> Let the library copy the array twice.

**Block copies.** `Arrays.copyOf` creates the longer array with the first copy, `System.arraycopy` writes the second one behind it. Both copy blocks of memory, which is faster than a loop over the elements.

* Time: **O(n)** — `2n` numbers are copied.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1929/v2/ConcatenationOfArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1929/v2/ConcatenationOfArrayTest.java` | JUnit 6 tests |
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

* [v1-write-both-copies](../v1-write-both-copies/README.md): Write both copies (`O(n)` time, `O(n)` space)
