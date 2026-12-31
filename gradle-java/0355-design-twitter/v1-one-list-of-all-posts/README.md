# 355. Design Twitter — v1: One list of all posts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-twitter/)

## Problem

Design a simplified Twitter:
* `postTweet(userId, tweetId)`;
* `getNewsFeed(userId)`: the 10 most recent tweet ids posted by the user or anyone they follow, newest first;
* `follow(followerId, followeeId)` and `unfollow(followerId, followeeId)`.

**Example**
```
postTweet(1,5); getNewsFeed(1) → [5]; follow(1,2); postTweet(2,6);
getNewsFeed(1) → [6,5]; unfollow(1,2); getNewsFeed(1) → [5]
```

**Constraints**
* At most `3 * 10^4` calls.

## Approach: One list of all posts

> Scan all posts from the newest until ten fit.

**Simple storage.** All posts stand in one list in order of time. For a news feed, go backwards and take posts of the user and of followed people. If these rarely post, almost the whole list is read.

* Time: **O(T)** — for the feed with `T` posts; the other methods take O(1).
* Space: **O(T + E)** — posts and `E` follow relations.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0355/v1/Twitter.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0355/v1/TwitterTest.java` | JUnit 6 tests |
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

* [v2-hash-maps-k-way-merge](../v2-hash-maps-k-way-merge/README.md): Hash maps + k-way merge (`O(F log F)` time, `O(T + E)` space)
