package com.jk.explore.problems.leetcode.p0935.v1;

import java.util.*;

public class KnightDialer {

    private static final int[][] MOVES = {{4, 6}, {6, 8}, {7, 9}, {4, 8}, {0, 3, 9}, {}, {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

    private int[][] memo;

    public int knightDialer(int n) {
        memo = new int[n][10];
        long total = 0;
        for (int d = 0; d < 10; d++) total += count(d, n - 1);
        return (int) (total % 1_000_000_007);
    }

    private int count(int d, int jumps) {
        if (jumps == 0) return 1;
        if (memo[jumps][d] > 0) return memo[jumps][d];
        long sum = 0;
        for (int to : MOVES[d]) sum += count(to, jumps - 1);
        return memo[jumps][d] = (int) (sum % 1_000_000_007);
    }
}
