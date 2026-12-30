# 1604. Alert Using Same Key-Card Three or More Times in a One Hour Period

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/)

## Problem

`keyName[i]` used the key-card at `keyTime[i]` (`"HH:MM"`, all on one day). Return the names, in alphabetical order, of everybody who used it at least three times within one hour (60 minutes included).

**Example**
```
daniel 10:00, 10:40, 11:00; luis 09:00, 11:00, 13:00, 15:00 → ["daniel"]
alice 12:01, 12:00, 18:00; bob 21:00, 21:20, 21:30, 23:00   → ["bob"]
```

**Constraints**
* up to `10^5` uses

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-all-records-together](v1-sort-all-records-together/README.md) | Sort all records together | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-all-records-together/animation/index.html) |
| [v2-sort-the-times-of-each-person](v2-sort-the-times-of-each-person/README.md) | Sort the times of each person | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-the-times-of-each-person/animation/index.html) |
