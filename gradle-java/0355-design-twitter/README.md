# 355. Design Twitter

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

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-list-of-all-posts](v1-one-list-of-all-posts/README.md) | One list of all posts | `O(T)` | `O(T + E)` | [▶ animation](v1-one-list-of-all-posts/animation/index.html) |
| [v2-hash-maps-k-way-merge](v2-hash-maps-k-way-merge/README.md) | Hash maps + k-way merge | `O(F log F)` | `O(T + E)` | [▶ animation](v2-hash-maps-k-way-merge/animation/index.html) |
