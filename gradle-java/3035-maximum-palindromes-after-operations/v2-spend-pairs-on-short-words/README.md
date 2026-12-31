# 3035. Maximum Palindromes After Operations — v2: Spend pairs on short words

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

## Approach: Spend pairs on short words

> Letters can move anywhere, so only the number of equal pairs and the word lengths matter.

**Pairs are the resource.** A palindrome of length `L` needs `L / 2` pairs of equal letters; a middle letter can be anything left over. Count the pairs in all words together and serve the shortest words first.

* Time: **O(C + n log n)** — `C` characters, then sorting the lengths.
* Space: **O(n)** — the lengths.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3035/v2/MaximumPalindromes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3035/v2/MaximumPalindromesTest.java` | JUnit 6 tests |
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

* [v1-choose-words-with-a-knapsack](../v1-choose-words-with-a-knapsack/README.md): Choose words with a knapsack (`O(n · C)` time, `O(C)` space)
