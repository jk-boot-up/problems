# 1108. Defanging an IP Address

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/defanging-an-ip-address/)

## Problem

Return the IP address with every `.` replaced by `[.]`.

**Example**
```
"1.1.1.1" → "1[.]1[.]1[.]1"
```

**Constraints**
* a valid IPv4 address

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-library-replace](v1-library-replace/README.md) | Library replace | `O(n)` | `O(n)` | [▶ animation](v1-library-replace/animation/index.html) |
| [v2-copy-with-replacement](v2-copy-with-replacement/README.md) | Copy with replacement | `O(n)` | `O(n)` | [▶ animation](v2-copy-with-replacement/animation/index.html) |
