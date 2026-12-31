# 3035. Maximum Palindromes After Operations — v1: Choose words with a knapsack

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-palindromes-after-operations/)

## Problem

You may swap any two characters, also between different `words`, any number of times. Return the largest number of words that can be palindromes at the same time.

**Example**
```
["abbb","ba","aa"] → 3
["abc","ab"]       → 2
["cd","ef","a"]    → 1
```

**Constraints**
* `1 <= words.length <= 1000`, `1 <= words[i].length <= 100`

## Approach: Choose words with a knapsack

> Find the largest number of words whose needs fit into the available pairs.

**Dynamic programming.** `most[p]` is the largest number of words that can be served with `p` pairs. Each word either costs `length / 2` pairs or is left out. The greedy order makes this table unnecessary, but it proves the same result.

* Time: **O(n · C)** — words times pairs.
* Space: **O(C)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3035/v1/MaximumPalindromes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3035/v1/MaximumPalindromesTest.java` | JUnit 6 tests |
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

* [v2-spend-pairs-on-short-words](../v2-spend-pairs-on-short-words/README.md): Spend pairs on short words (`O(C + n log n)` time, `O(n)` space)
