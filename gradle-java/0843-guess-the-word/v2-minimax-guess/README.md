# 843. Guess the Word — v2: Minimax guess

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/guess-the-word/)

## Problem

`words` holds unique six-letter words, one of them secret. `Master.guess(word)` returns the number of positions that match the secret, or -1 if the word is not in the list. Find the secret with at most `allowedGuesses` (10 to 30) calls.

**Example**
```
secret "acckzz", words ["acckzz","ccbazz","eiowzz","abcczz"] → found
secret "hamada", words ["hamada","khaled"]                    → found
```

**Constraints**
* `1 <= words.length <= 100`

## Approach: Minimax guess

> Guess the word whose worst answer leaves the fewest candidates, then keep only the words that fit the answer.

**Use every answer.** After a guess with answer `m`, the secret matches the guess in exactly `m` positions, so drop all other words. To shrink the list quickly, pick the guess whose largest group of words with the same answer is as small as possible.

* Time: **O(g · n²)** — comparing all pairs for each of the `g` guesses.
* Space: **O(n)** — the candidates.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0843/v2/GuessTheWord.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0843/v2/GuessTheWordTest.java` | JUnit 6 tests |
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

* [v1-guess-the-first-candidate](../v1-guess-the-first-candidate/README.md): Guess the first candidate (`O(g · n)` time, `O(n)` space)
