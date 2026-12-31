# 929. Unique Email Addresses — v2: Normal form in a set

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

## Approach: Normal form in a set

> Bring each address into its normal form and count the different ones.

**Normalize.** Cut the local name at the first `+`, remove its dots and append the domain. A set keeps each normal form once.

* Time: **O(L)** — `L` is the number of all characters.
* Space: **O(L)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0929/v2/UniqueEmails.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0929/v2/UniqueEmailsTest.java` | JUnit 6 tests |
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

* [v1-compare-with-all-earlier-ones](../v1-compare-with-all-earlier-ones/README.md): Compare with all earlier ones (`O(n² · l)` time, `O(1)` space)
