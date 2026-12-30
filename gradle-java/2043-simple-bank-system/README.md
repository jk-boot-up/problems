# 2043. Simple Bank System

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/simple-bank-system/)

## Problem

A bank has accounts `1..n` with starting balances. `transfer(a, b, money)`, `deposit(a, money)` and `withdraw(a, money)` return whether the transaction is
valid (the accounts exist and the paying account has enough) and apply it only if it is.

**Example**
```
balance = [10,100,20,50,30]
withdraw(3,10) → true, transfer(5,1,20) → true, deposit(5,20) → true
transfer(3,4,15) → false (only 10 left), withdraw(10,50) → false (no such account)
```

**Constraints**
* `1 <= n <= 10^5`, `0 <= balance[i], money <= 10^12`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-accounts-in-a-hash-map](v1-accounts-in-a-hash-map/README.md) | Accounts in a hash map | `O(1)` | `O(n)` | [▶ animation](v1-accounts-in-a-hash-map/animation/index.html) |
| [v2-validate-then-apply](v2-validate-then-apply/README.md) | Validate, then apply | `O(1)` | `O(n)` | [▶ animation](v2-validate-then-apply/animation/index.html) |
