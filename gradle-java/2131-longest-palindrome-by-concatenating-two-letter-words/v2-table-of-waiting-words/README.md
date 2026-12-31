# 2131. Longest Palindrome by Concatenating Two Letter Words — v2: Table of waiting words

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindrome-by-concatenating-two-letter-words/)

## Problem

All words have two letters. Choose some of them and join them in any order to get the longest possible palindrome; each can be used once. Return its length.

**Example**
```
["lc","cl","gg"]                → 6   ("lcggcl")
["ab","ty","yt","lc","cl","ab"] → 8
["cc","ll","xx"]                → 2
```

**Constraints**
* `1 <= words.length <= 10^5`

## Approach: Table of waiting words

> Each word either finds its waiting mirror word or waits itself.

**Pairs outside, one twin in the middle.** A word and its reverse go to opposite sides and add 4. This also holds for two equal twins like `gg`. In the end, one unpaired twin word may stand in the middle and adds 2. A 26 × 26 table counts the waiting words.

* Time: **O(n)** — one table access per word.
* Space: **O(1)** — 676 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2131/v2/PalindromeFromWords.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2131/v2/PalindromeFromWordsTest.java` | JUnit 6 tests |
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

* [v1-search-a-partner](../v1-search-a-partner/README.md): Search a partner (`O(n²)` time, `O(n)` space)
