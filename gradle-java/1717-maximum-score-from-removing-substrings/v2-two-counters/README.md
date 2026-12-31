# 1717. Maximum Score From Removing Substrings — v2: Two counters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-score-from-removing-substrings/)

## Problem

Removing a substring `"ab"` gives `x` points, removing `"ba"` gives `y` points. Repeat as often as possible. Return the largest total.

**Example**
```
"cdbcbbaaabab", x = 4, y = 5   → 19
"aabbaaxybbaabb", x = 5, y = 4 → 20
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= x, y <= 10^4`

## Approach: Two counters

> Remove the more valuable pair wherever possible, then the other one from what is left.

**Greedy.** Between other letters, the number of removable pairs is always `min(#a, #b)`, in any order. So get as many expensive pairs as possible. For the expensive pair `first second`: count waiting `first` letters; a `second` either completes a pair or stays. When the part ends, the letters left have the form `second…first…`; they form `min` cheap pairs.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1717/v2/MaximumGain.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1717/v2/MaximumGainTest.java` | JUnit 6 tests |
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

* [v1-two-passes-with-a-stack](../v1-two-passes-with-a-stack/README.md): Two passes with a stack (`O(n)` time, `O(n)` space)
