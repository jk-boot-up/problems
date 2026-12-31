# 929. Unique Email Addresses — v1: Compare with all earlier ones

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-email-addresses/)

## Problem

In the part before `@`, dots are ignored and everything from the first `+` on is ignored. The domain counts as it is. Return how many different addresses receive mail.

**Example**
```
["test.email+alex@leetcode.com","test.e.mail+bob.cathy@leetcode.com","testemail+david@lee.tcode.com"] → 2
["a@leetcode.com","b@leetcode.com","c@leetcode.com"] → 3
```

**Constraints**
* up to `100` addresses with up to `100` characters

## Approach: Compare with all earlier ones

> Compare two addresses character by character and skip what is ignored.

**Two pointers instead of a set.** While both pointers are in the local names, skip dots, and jump from a plus sign to the `@`. An address counts if it differs from all earlier ones.

* Time: **O(n² · l)** — all pairs of `n` addresses of length `l`.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0929/v1/UniqueEmails.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0929/v1/UniqueEmailsTest.java` | JUnit 6 tests |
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

* [v2-normal-form-in-a-set](../v2-normal-form-in-a-set/README.md): Normal form in a set (`O(L)` time, `O(L)` space)
