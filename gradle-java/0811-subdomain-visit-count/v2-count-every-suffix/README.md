# 811. Subdomain Visit Count — v2: Count every suffix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subdomain-visit-count/)

## Problem

Each entry is `"count domain"`. A visit to `discuss.leetcode.com` also counts for `leetcode.com` and `com`. Return the total counts of all domains in the same format, in any order.

**Example**
```
["9001 discuss.leetcode.com"] → ["9001 discuss.leetcode.com","9001 leetcode.com","9001 com"]
```

**Constraints**
* up to `100` entries with two or three parts

## Approach: Count every suffix

> A visit counts for the domain itself and for each part after a dot.

**Hash map from domain to count.** Read the number, then cut off the first part of the domain again and again until no dot is left. Add the number for each remaining text.

* Time: **O(L)** — total length of all entries; a domain has at most three parts.
* Space: **O(L)** — the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0811/v2/SubdomainVisits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0811/v2/SubdomainVisitsTest.java` | JUnit 6 tests |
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

* [v1-trie-from-right-to-left](../v1-trie-from-right-to-left/README.md): Trie from right to left (`O(L)` time, `O(L)` space)
