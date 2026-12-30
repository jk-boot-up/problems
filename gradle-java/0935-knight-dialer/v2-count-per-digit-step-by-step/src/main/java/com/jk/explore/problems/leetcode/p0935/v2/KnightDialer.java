package com.jk.explore.problems.leetcode.p0935.v2;

import java.util.Arrays;

public class KnightDialer {

    private static final int[][] MOVES = {{4, 6}, {6, 8}, {7, 9}, {4, 8}, {0, 3, 9}, {}, {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

    public int knightDialer(int n) {
        int mod = 1_000_000_007;
        long[] ways = new long[10];
        Arrays.fill(ways, 1);
        for (int step = 1; step < n; step++) {
            long[] next = new long[10];
            for (int d = 0; d < 10; d++) {
                for (int from : MOVES[d]) next[d] += ways[from];
                next[d] %= mod;
            }
            ways = next;
        }
        long total = 0;
        for (long w : ways) total += w;
        return (int) (total % mod);
    }
}
