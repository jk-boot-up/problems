package com.jk.explore.problems.leetcode.p1000.v1;

import java.util.*;

public class MergeStones {

    private static final int NONE = 1_000_000;
    private int[] prefix;
    private Integer[][][] memo;
    private int k;

    public int mergeStones(int[] stones, int k) {
        int n = stones.length;
        this.k = k;
        prefix = new int[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + stones[i];
        memo = new Integer[n][n][k + 1];
        int cost = piles(0, n - 1, 1);
        return cost >= NONE ? -1 : cost;
    }

    private int piles(int i, int j, int m) {
        if (i == j) return m == 1 ? 0 : NONE;
        if (m > j - i + 1) return NONE;
        if (memo[i][j][m] != null) return memo[i][j][m];
        int best = NONE;
        if (m == 1) best = Math.min(NONE, piles(i, j, k) + prefix[j + 1] - prefix[i]);
        else for (int mid = i; mid < j; mid += k - 1) best = Math.min(best, piles(i, mid, 1) + piles(mid + 1, j, m - 1));
        return memo[i][j][m] = best;
    }
}
