package com.jk.explore.problems.leetcode.p2484.v1;

import java.util.*;

public class CountPalindromicSubsequences {

    public int countPalindromes(String s) {
        int n = s.length();
        long mod = 1_000_000_007;
        long[][] inner = new long[n + 2][n + 2]; // palindromes of the previous length in s[i..j], 1-based
        for (int i = 1; i <= n; i++) for (int j = i; j <= n; j++) inner[i][j] = j - i + 1;
        for (int length = 3; length <= 5; length += 2) {
            long[][] next = new long[n + 2][n + 2];
            for (int i = n; i >= 1; i--) {
                for (int j = i + 1; j <= n; j++) {
                    next[i][j] = next[i + 1][j] + next[i][j - 1] - next[i + 1][j - 1];
                    if (s.charAt(i - 1) == s.charAt(j - 1)) next[i][j] += inner[i + 1][j - 1];
                    next[i][j] = (next[i][j] % mod + mod) % mod;
                }
            }
            inner = next;
        }
        return (int) inner[1][n];
    }
}
