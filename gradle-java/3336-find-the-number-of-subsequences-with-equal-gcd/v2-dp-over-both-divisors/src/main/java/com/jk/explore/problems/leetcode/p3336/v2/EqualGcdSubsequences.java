package com.jk.explore.problems.leetcode.p3336.v2;

import java.util.*;

public class EqualGcdSubsequences {

    public int subsequencePairCount(int[] nums) {
        int mod = 1_000_000_007, max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[][] ways = new int[max + 1][max + 1];
        ways[0][0] = 1;
        for (int x : nums) {
            int[] g = new int[max + 1];
            for (int a = 0; a <= max; a++) g[a] = gcd(a, x);
            int[][] next = new int[max + 1][];
            for (int a = 0; a <= max; a++) next[a] = ways[a].clone();
            for (int a = 0; a <= max; a++) {
                for (int b = 0; b <= max; b++) {
                    int w = ways[a][b];
                    if (w == 0) continue;
                    next[g[a]][b] = (next[g[a]][b] + w) % mod;
                    next[a][g[b]] = (next[a][g[b]] + w) % mod;
                }
            }
            ways = next;
        }
        long total = 0;
        for (int d = 1; d <= max; d++) total += ways[d][d];
        return (int) (total % mod);
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
