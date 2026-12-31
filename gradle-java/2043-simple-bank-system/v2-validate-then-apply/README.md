# 2043. Simple Bank System — v2: Validate, then apply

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

## Approach: Validate, then apply

> Check that the accounts exist and hold enough money before changing any balance.

**All or nothing.** Account numbers start at 1, so account `a` lives at `balance[a - 1]`. Reject any account outside `1..n`. A transfer is a withdrawal
followed by a deposit, but the target must be validated first, so that no money disappears. Amounts reach 10^12, so use `long`.

* Time: **O(1)** — per transaction.
* Space: **O(n)** — the balances.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2043/v2/SimpleBankSystem.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2043/v2/SimpleBankSystemTest.java` | JUnit 6 tests |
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

* [v1-accounts-in-a-hash-map](../v1-accounts-in-a-hash-map/README.md): Accounts in a hash map (`O(1)` time, `O(n)` space)
