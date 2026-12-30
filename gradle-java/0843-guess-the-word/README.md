# 843. Guess the Word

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

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-guess-the-first-candidate](v1-guess-the-first-candidate/README.md) | Guess the first candidate | `O(g · n)` | `O(n)` | [▶ animation](v1-guess-the-first-candidate/animation/index.html) |
| [v2-minimax-guess](v2-minimax-guess/README.md) | Minimax guess | `O(g · n²)` | `O(n)` | [▶ animation](v2-minimax-guess/animation/index.html) |
