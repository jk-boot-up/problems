package com.jk.explore.problems.leetcode.p0741.v2;

import java.util.Arrays;

public class CherryPickup {

    public int cherryPickup(int[][] grid) {
        int n = grid.length, none = -1_000_000;
        int[][] dp = new int[n][n];
        for (int[] row : dp) Arrays.fill(row, none);
        dp[0][0] = grid[0][0];
        for (int t = 1; t <= 2 * n - 2; t++) {
            int[][] next = new int[n][n];
            for (int[] row : next) Arrays.fill(row, none);
            for (int a = Math.max(0, t - n + 1); a <= Math.min(n - 1, t); a++) {
                for (int b = a; b <= Math.min(n - 1, t); b++) {
                    int ga = grid[a][t - a], gb = grid[b][t - b];
                    if (ga < 0 || gb < 0) continue;
                    int best = dp[a][b];
                    if (a > 0) best = Math.max(best, dp[a - 1][b]);
                    if (b > a) best = Math.max(best, dp[a][b - 1]);
                    if (a > 0) best = Math.max(best, dp[a - 1][b - 1]);
                    next[a][b] = best + (a == b ? ga : ga + gb);
                }
            }
            dp = next;
        }
        return Math.max(0, dp[n - 1][n - 1]);
    }
}
