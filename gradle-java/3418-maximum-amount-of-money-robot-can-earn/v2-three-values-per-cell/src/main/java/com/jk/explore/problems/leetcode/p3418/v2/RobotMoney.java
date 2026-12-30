package com.jk.explore.problems.leetcode.p3418.v2;

import java.util.Arrays;

public class RobotMoney {

    public int maximumAmount(int[][] coins) {
        int n = coins[0].length;
        int[][] best = new int[n + 1][3]; // best[0]: border on the left
        for (int[] b : best) Arrays.fill(b, Integer.MIN_VALUE / 2);
        Arrays.fill(best[1], 0); // so that the first cell has a predecessor
        for (int[] row : coins) {
            for (int c = 1; c <= n; c++) {
                for (int k = 2; k >= 0; k--) {
                    int value = Math.max(best[c][k], best[c - 1][k]) + row[c - 1];
                    if (k > 0) value = Math.max(value, Math.max(best[c][k - 1], best[c - 1][k - 1]));
                    best[c][k] = value;
                }
            }
        }
        return best[n][2];
    }
}
