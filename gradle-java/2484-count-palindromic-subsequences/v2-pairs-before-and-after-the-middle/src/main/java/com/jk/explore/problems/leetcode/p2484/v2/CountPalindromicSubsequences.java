package com.jk.explore.problems.leetcode.p2484.v2;

import java.util.*;

public class CountPalindromicSubsequences {

    public int countPalindromes(String s) {
        long mod = 1_000_000_007, total = 0;
        long[][] before = new long[10][10], after = new long[10][10];
        long[] left = new long[10], right = new long[10];
        for (int i = s.length() - 1; i >= 0; i--) {
            int d = s.charAt(i) - '0';
            for (int e = 0; e < 10; e++) after[d][e] += right[e];
            right[d]++;
        }
        for (char ch : s.toCharArray()) {
            int d = ch - '0';
            right[d]--;
            for (int e = 0; e < 10; e++) after[d][e] -= right[e];
            for (int a = 0; a < 10; a++)
                for (int b = 0; b < 10; b++) total = (total + before[a][b] * after[b][a] % mod) % mod;
            for (int e = 0; e < 10; e++) before[e][d] += left[e];
            left[d]++;
        }
        return (int) total;
    }
}
